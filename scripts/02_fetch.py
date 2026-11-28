#!/usr/bin/env python3.12
"""Stage 1: provenance-first acquisition. Resolve YouTube identity, then fetch captions.

Resumable: every state lives in data/pipeline.db. Safe to re-run.
"""
import argparse
import csv
import difflib
import hashlib
import html
import json
import os
import random
import re
import shutil
import subprocess
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from typing import Any, Dict, List, Optional, Tuple

try:
    import yt_dlp  # noqa: F401
except ImportError:
    from common import ROOT as _ROOT
    venv_python = _ROOT / ".venv-hackertube" / "bin" / "python"
    if venv_python.exists() and os.path.realpath(sys.executable) != os.path.realpath(str(venv_python)):
        os.execv(str(venv_python), [str(venv_python)] + sys.argv)
    sys.exit("yt_dlp is not importable. Run with the .venv-hackertube python3.12.")

from common import (DATA, atomic_write, connect, estimate_tokens, fmt_mmss, norm_key, now_utc,
                    talk_paths)

SLEEP_REQ = ["--sleep-requests", "1.5"]
SLEEP_DL = ["--sleep-requests", "1.5", "--sleep-interval", "4", "--max-sleep-interval", "10"]
RATE_LIMIT_MARKERS = ("http error 429", "too many requests", "sign in to confirm", "not a bot",
                      "confirm you’re not a bot", "confirm you're not a bot")
CLIP_WORDS = ("reaction", "shorts", "#shorts", "highlights", "trailer", "clip", "teaser", "reupload", "review")
VERIFY_THRESHOLD = 0.85
MAX_RETRIES = 2


class Breaker:
    """3 consecutive rate-limit or bot-check responses open the breaker."""

    def __init__(self, conn_factory) -> None:
        self.lock = threading.Lock()
        self.strikes = 0
        self.open = False
        self.conn_factory = conn_factory

    def hit(self, detail: str) -> None:
        with self.lock:
            self.strikes += 1
            if self.strikes >= 3 and not self.open:
                self.open = True
                conn = self.conn_factory()
                with conn:
                    conn.execute("INSERT OR REPLACE INTO kv VALUES ('breaker_open', ?)",
                                 (f"{now_utc()} {detail[:200]}",))
                conn.close()

    def ok(self) -> None:
        with self.lock:
            self.strikes = 0


class RateLimited(Exception):
    pass


def run_ytdlp(args: List[str], breaker: Breaker, timeout: int = 180) -> Tuple[str, str]:
    cmd = [sys.executable, "-m", "yt_dlp"] + args
    last_err = ""
    for attempt in range(MAX_RETRIES + 1):
        if breaker.open:
            raise RateLimited("circuit breaker open")
        try:
            proc = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
        except subprocess.TimeoutExpired:
            last_err = "timeout"
            time.sleep(5 * (attempt + 1))
            continue
        err_low = proc.stderr.lower()
        if any(marker in err_low for marker in RATE_LIMIT_MARKERS):
            breaker.hit(proc.stderr.strip().splitlines()[-1] if proc.stderr.strip() else "rate limit")
            last_err = "rate limited: " + (proc.stderr.strip().splitlines() or [""])[-1][:200]
            if breaker.open:
                raise RateLimited(last_err)
            time.sleep(20 * (attempt + 1))
            continue
        if proc.returncode == 0:
            breaker.ok()
            return proc.stdout, proc.stderr
        last_err = (proc.stderr.strip().splitlines() or ["unknown error"])[-1][:300]
        if "private video" in err_low or "video unavailable" in err_low or "removed" in err_low:
            break
        time.sleep(5 * (attempt + 1))
    raise RuntimeError(last_err or "yt-dlp failed")


def title_similarity(wanted: str, found: str) -> float:
    a, b = norm_key(wanted.rstrip(".… ")), norm_key(found)
    if not a or not b:
        return 0.0
    full = difflib.SequenceMatcher(None, a, b).ratio()
    if wanted.rstrip().endswith(("...", "…")):
        full = max(full, difflib.SequenceMatcher(None, a, b[:len(a)]).ratio())
    return full


def score_candidate(rec: Dict[str, Any], cand: Dict[str, Any]) -> Tuple[float, Dict[str, float]]:
    want_ch, got_ch = norm_key(rec["channel"]), norm_key(cand.get("channel") or cand.get("uploader") or "")
    ch_ratio = difflib.SequenceMatcher(None, want_ch, got_ch).ratio() if want_ch and got_ch else 0.0
    contains = bool(want_ch and got_ch and (want_ch in got_ch or got_ch in want_ch))
    channel_score = 0.40 if (ch_ratio >= 0.85 or contains) else 0.20 if ch_ratio >= 0.6 else 0.0
    expected = rec["duration_sec"]
    got_dur = cand.get("duration") or 0
    delta = abs(got_dur - expected) / max(expected, 1)
    duration_score = 0.30 if delta <= 0.05 else 0.15 if delta <= 0.10 else 0.0
    title_score = 0.20 * title_similarity(rec["title"], cand.get("title") or "")
    cand_title = (cand.get("title") or "").lower()
    clip = any(w in cand_title for w in CLIP_WORDS) and not any(w in rec["title"].lower() for w in CLIP_WORDS)
    nonclip_score = 0.0 if (clip or (got_dur and got_dur < 0.5 * expected)) else 0.10
    parts = {"channel": channel_score, "duration": duration_score, "title": round(title_score, 4),
             "nonclip": nonclip_score}
    return round(sum(parts.values()), 4), parts


def resolve_identity(rec: Dict[str, Any], breaker: Breaker) -> Dict[str, Any]:
    query_title = rec["title"].rstrip(".… ")
    out, _ = run_ytdlp(SLEEP_REQ + ["--flat-playlist", "-J", "--no-warnings",
                                    f"ytsearch5:{query_title} {rec['channel']}"], breaker)
    entries = json.loads(out).get("entries") or []
    enriched = 0
    for cand in entries:
        # Flat search results sometimes carry no channel. Read the channel from the video page for the likeliest hits only.
        if cand.get("channel") or cand.get("uploader") or enriched >= 2:
            continue
        near = abs((cand.get("duration") or 0) - rec["duration_sec"]) <= 0.10 * rec["duration_sec"]
        if near and title_similarity(rec["title"], cand.get("title") or "") >= 0.6:
            info_out, _ = run_ytdlp(SLEEP_REQ + ["-J", "--no-warnings", "--no-playlist", "--skip-download",
                                                 f"https://www.youtube.com/watch?v={cand['id']}"], breaker)
            cand["channel"] = json.loads(info_out).get("channel")
            enriched += 1
    scored = []
    for cand in entries:
        score, parts = score_candidate(rec, cand)
        scored.append({"id": cand.get("id"), "title": cand.get("title"),
                       "channel": cand.get("channel") or cand.get("uploader"),
                       "duration": cand.get("duration"), "score": score, "parts": parts})
    scored.sort(key=lambda c: -c["score"])
    best = scored[0] if scored else None
    result = {"candidates_json": json.dumps(scored), "match_score": best["score"] if best else 0.0}
    if best and best["score"] >= VERIFY_THRESHOLD:
        result.update(identity_status="verified", video_id=best["id"],
                      url=f"https://www.youtube.com/watch?v={best['id']}")
    else:
        result.update(identity_status="needs_review", video_id=None, url=None)
    return result


def choose_captions(info: Dict[str, Any]) -> Optional[Tuple[str, str, str]]:
    """Return (kind, lang, source_label). Order: manual en, auto en, original-language."""
    manual = {k: v for k, v in (info.get("subtitles") or {}).items() if k != "live_chat" and v}
    auto = {k: v for k, v in (info.get("automatic_captions") or {}).items() if v}
    for lang in sorted(manual):
        if lang == "en" or lang.startswith("en-"):
            return "manual", lang, "manual-en"
    orig_langs = [k for k in auto if k.endswith("-orig")]
    english_orig = "en-orig" in auto
    if english_orig:
        return "auto", "en-orig", "auto-en"
    if not orig_langs and "en" in auto:
        return "auto", "en", "auto-en"
    if manual:
        lang = sorted(manual)[0]
        return "manual", lang, "original-language"
    if orig_langs:
        return "auto", sorted(orig_langs)[0], "original-language"
    if "en" in auto:
        return "auto", "en", "auto-en"
    return None


TIME_RE = re.compile(r"(?:(\d+):)?(\d{2}):(\d{2})[.,](\d{3})\s+-->\s+(?:(\d+):)?(\d{2}):(\d{2})[.,](\d{3})")
TAG_RE = re.compile(r"<[^>]+>")


def parse_vtt(text: str) -> List[Tuple[float, float, List[str]]]:
    cues: List[Tuple[float, float, List[str]]] = []
    blocks = re.split(r"\n\s*\n", text.replace("\r\n", "\n"))
    for block in blocks:
        lines = block.split("\n")
        for idx, line in enumerate(lines):
            match = TIME_RE.search(line)
            if match:
                g = match.groups()
                start = int(g[0] or 0) * 3600 + int(g[1]) * 60 + int(g[2]) + int(g[3]) / 1000
                end = int(g[4] or 0) * 3600 + int(g[5]) * 60 + int(g[6]) + int(g[7]) / 1000
                body = []
                for raw in lines[idx + 1:]:
                    clean = re.sub(r"\s+", " ", html.unescape(TAG_RE.sub("", raw))).strip()
                    if clean:
                        body.append(clean)
                cues.append((start, end, body))
                break
    return cues


def build_segments(cues: List[Tuple[float, float, List[str]]], rolling: bool) -> List[Dict[str, Any]]:
    """Rolling-caption deduplication only: drop lines already shown by the previous cue."""
    segments: List[Dict[str, Any]] = []
    prev_lines: List[str] = []
    for start, _end, lines in cues:
        if rolling:
            fresh = [ln for ln in lines if ln not in prev_lines]
        else:
            fresh = [] if lines == prev_lines else list(lines)
        prev_lines = lines
        if fresh:
            segments.append({"seg_id": f"s{len(segments) + 1:05d}", "start_sec": round(start, 3),
                             "timestamp": fmt_mmss(start), "text": " ".join(fresh)})
    return segments


def write_transcript(path, talk: Dict[str, Any], rec: Dict[str, Any], source: str, segments: List[Dict[str, Any]]) -> None:
    lines = [f"TITLE: {talk['title']}", f"TALK_ID: {talk['talk_id']}", f"DURATION: {talk['duration_str']}",
             f"CAPTION_SOURCE: {source}", "ANCHORS: [MM:SS] where MM is total minutes; one anchor about every 45 seconds", ""]
    paragraph: List[str] = []
    last_anchor = -1000.0
    for seg in segments:
        if seg["start_sec"] - last_anchor >= 45:
            if paragraph:
                lines.append(" ".join(paragraph))
                lines.append("")
            paragraph = [f"[{seg['timestamp']}]"]
            last_anchor = seg["start_sec"]
        paragraph.append(seg["text"])
    if paragraph:
        lines.append(" ".join(paragraph))
    atomic_write(path, "\n".join(lines) + "\n")


VISUAL_TITLE_CUES = ("demo", "demonstrat", "live cod", "live-cod", "livecod", "live stream", "livestream",
                     "teardown", "decap", "bret victor", "sketchpad", "symbolics", "browser hacking",
                     "let's port", "visuali", "hands-on", "walk through", "walkthrough")
VISUAL_TEXT_CUES = ("as you can see", "you can see", "on the screen", "on screen", "look at this", "right here",
                    "over here", "this slide", "next slide", "as i type", "let me show", "i'm going to show",
                    "if i click", "let me type", "what you're seeing", "you see here", "i'll drag", "i drag")


def visual_dependency(title: str, full_text: str, word_count: int) -> str:
    low_title = title.lower()
    if any(cue in low_title for cue in VISUAL_TITLE_CUES):
        return "high"
    if word_count < 50:
        return "low"
    low = full_text.lower()
    hits = sum(low.count(cue) for cue in VISUAL_TEXT_CUES)
    density = hits / (word_count / 1000.0)
    return "high" if density >= 4 else "medium" if density >= 1.5 else "low"


def captions_via_ytdlp(rec: Dict[str, Any], talk: Dict[str, Any], info: Dict[str, Any], choice: Tuple[str, str, str],
                       breaker: Breaker, cookies: Optional[str]) -> str:
    kind, lang, _label = choice
    tmp_dir = DATA / "raw_captions" / f".tmp_{talk['talk_id']}"
    shutil.rmtree(tmp_dir, ignore_errors=True)
    tmp_dir.mkdir(parents=True, exist_ok=True)
    info_path = tmp_dir / "info.json"
    info_path.write_text(json.dumps(info), encoding="utf-8")
    args = SLEEP_DL + ["--skip-download", "--no-warnings", "--load-info-json", str(info_path),
                       "--write-subs" if kind == "manual" else "--write-auto-subs", "--sub-langs", lang,
                       "--sub-format", "vtt", "-o", str(tmp_dir / "cap.%(ext)s")]
    if cookies:
        args += ["--cookies-from-browser", cookies]
    run_ytdlp(args, breaker)
    found = sorted(tmp_dir.glob("*.vtt"))
    if not found:
        shutil.rmtree(tmp_dir, ignore_errors=True)
        raise RuntimeError("yt-dlp wrote no .vtt file")
    text = found[0].read_text(encoding="utf-8", errors="replace")
    shutil.rmtree(tmp_dir, ignore_errors=True)
    return text


def captions_via_transcript_api(video_id: str) -> Tuple[str, str, str, List[Tuple[float, float, List[str]]]]:
    from youtube_transcript_api import YouTubeTranscriptApi
    api = YouTubeTranscriptApi()
    listing = list(api.list(video_id))
    pick = None
    for tr in listing:
        if not tr.is_generated and tr.language_code.startswith("en"):
            pick, label = tr, "manual-en"
            break
    if pick is None:
        for tr in listing:
            if tr.is_generated and tr.language_code.startswith("en"):
                pick, label = tr, "auto-en"
                break
    if pick is None and listing:
        pick, label = listing[0], "original-language"
    if pick is None:
        raise RuntimeError("no transcripts via transcript-api")
    fetched = pick.fetch()
    cues = [(float(s.start), float(s.start) + float(s.duration), [re.sub(r"\s+", " ", html.unescape(s.text)).strip()])
            for s in fetched if s.text.strip()]
    return label, pick.language_code, "fallback", cues


def synth_vtt(cues: List[Tuple[float, float, List[str]]]) -> str:
    def stamp(sec: float) -> str:
        ms = int(round(sec * 1000))
        h, rem = divmod(ms, 3600000)
        m, rem = divmod(rem, 60000)
        s, ms = divmod(rem, 1000)
        return f"{h:02d}:{m:02d}:{s:02d}.{ms:03d}"
    out = ["WEBVTT", "Kind: captions (synthesized from youtube-transcript-api)", ""]
    for start, end, lines in cues:
        out.append(f"{stamp(start)} --> {stamp(end)}")
        out.extend(lines)
        out.append("")
    return "\n".join(out)


def fetch_recording(rec: Dict[str, Any], talk: Dict[str, Any], breaker: Breaker, cookies: Optional[str],
                    do_identity: bool, do_captions: bool) -> Dict[str, Any]:
    time.sleep(random.uniform(2.0, 5.0))
    result: Dict[str, Any] = {"rec_id": rec["rec_id"], "talk_id": talk["talk_id"]}
    try:
        if rec["identity_status"] in ("unresolved", "needs_review") and do_identity:
            result["identity"] = resolve_identity(rec, breaker)
            rec = dict(rec, **{k: v for k, v in result["identity"].items()})
        if not do_captions or rec["identity_status"] != "verified" or not rec.get("video_id"):
            return result
        url = rec["url"]
        info_args = SLEEP_REQ + ["-J", "--no-warnings", "--no-playlist", "--skip-download"]
        if cookies:
            info_args += ["--cookies-from-browser", cookies]
        out, _ = run_ytdlp(info_args + [url], breaker)
        info = json.loads(out)
        meta = {"video_title": info.get("title"), "video_channel": info.get("channel") or info.get("uploader"),
                "video_duration_sec": info.get("duration")}
        choice = choose_captions(info)
        vtt_text = None
        label = lang = None
        method = "yt-dlp"
        if choice:
            try:
                vtt_text = captions_via_ytdlp(rec, talk, info, choice, breaker, cookies)
                label, lang = choice[2], choice[1]
            except RateLimited:
                raise
            except RuntimeError as exc:
                result["ytdlp_caption_error"] = str(exc)
        if vtt_text is None and choice:
            try:
                label, lang, method, cues = captions_via_transcript_api(rec["video_id"])
                vtt_text = synth_vtt(cues)
            except Exception as exc:  # fallback is best effort
                result["fallback_error"] = str(exc)[:200]
        if vtt_text is None:
            result["fetch"] = dict(meta, fetch_status="no_captions" if not choice else "failed",
                                   caption_source="none", fetch_error=result.get("ytdlp_caption_error"))
            return result
        cues = parse_vtt(vtt_text)
        rolling = label.startswith("auto") or (label == "original-language" and "<c>" in vtt_text)
        segments = build_segments(cues, rolling=rolling)
        paths = talk_paths(talk["talk_id"], talk["slug"], talk["tier"])
        atomic_write(paths["vtt"], vtt_text)
        atomic_write(paths["segments"], "".join(json.dumps(s, ensure_ascii=False) + "\n" for s in segments))
        write_transcript(paths["transcript"], talk, rec, label, segments)
        full_text = " ".join(s["text"] for s in segments)
        words = len(full_text.split())
        result["fetch"] = dict(meta, fetch_status="ok", caption_source=label, caption_lang=lang,
                               word_count=words, est_tokens=estimate_tokens(full_text),
                               sha256=hashlib.sha256(vtt_text.encode("utf-8")).hexdigest(),
                               visual_dependency=visual_dependency(talk["title"], full_text, words),
                               fetch_error=None, fetched_at=now_utc(), method=method)
    except RateLimited as exc:
        result["rate_limited"] = str(exc)
    except Exception as exc:
        result["error"] = str(exc)[:300]
    return result


def apply_result(conn, result: Dict[str, Any]) -> None:
    with conn:
        ident = result.get("identity")
        if ident:
            conn.execute("UPDATE recordings SET identity_status=?, video_id=?, url=?, match_score=?, candidates_json=? WHERE rec_id=?",
                         (ident["identity_status"], ident["video_id"], ident["url"], ident["match_score"],
                          ident["candidates_json"], result["rec_id"]))
        fetch = result.get("fetch")
        if fetch:
            conn.execute("""UPDATE recordings SET video_title=?, video_channel=?, video_duration_sec=?, fetch_status=?,
                         caption_source=?, caption_lang=?, word_count=?, est_tokens=?, sha256=?, visual_dependency=?,
                         fetch_error=?, fetched_at=? WHERE rec_id=?""",
                         (fetch.get("video_title"), fetch.get("video_channel"), fetch.get("video_duration_sec"),
                          fetch["fetch_status"], fetch.get("caption_source"), fetch.get("caption_lang"),
                          fetch.get("word_count"), fetch.get("est_tokens"), fetch.get("sha256"),
                          fetch.get("visual_dependency"), fetch.get("fetch_error"), fetch.get("fetched_at") or now_utc(),
                          result["rec_id"]))
        elif result.get("error"):
            conn.execute("UPDATE recordings SET fetch_status='failed', fetch_error=? WHERE rec_id=?",
                         (result["error"], result["rec_id"]))


def export_needs_review(conn) -> int:
    rows = conn.execute("""SELECT r.talk_id, r.rec_id, r.title, r.channel, r.duration_str, r.match_score, r.candidates_json
                           FROM recordings r WHERE r.identity_status='needs_review' AND r.is_primary=1
                           ORDER BY r.talk_id""").fetchall()
    path = DATA / "needs_review.csv"
    tmp = path.with_suffix(".csv.tmp")
    with open(tmp, "w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["talk_id", "rec_id", "title", "channel", "duration", "best_score", "best_candidate_url", "candidates"])
        for row in rows:
            cands = json.loads(row["candidates_json"] or "[]")
            best = cands[0] if cands else {}
            writer.writerow([row["talk_id"], row["rec_id"], row["title"], row["channel"], row["duration_str"],
                             row["match_score"], f"https://www.youtube.com/watch?v={best['id']}" if best.get("id") else "",
                             "; ".join(f"{c['id']}={c['score']} {c['channel']} {c['duration']}s" for c in cands)])
    os.replace(tmp, path)
    return len(rows)


def report(conn, where: str, params: List[Any]) -> None:
    rows = conn.execute(f"""SELECT t.talk_id, t.tier, t.pilot_role, t.duration_str, t.title, r.identity_status, r.match_score,
                            r.caption_source, r.word_count, r.est_tokens, r.visual_dependency, r.fetch_status, r.url, r.fetch_error
                            FROM talks t JOIN recordings r ON r.rec_id=t.primary_rec_id {where}
                            ORDER BY t.pilot_role, t.tier, t.priority_score DESC""", params).fetchall()
    print("\nACQUISITION REPORT")
    for r in rows:
        print(f"- {r['talk_id']} T{r['tier']} {r['pilot_role'] or ''} | {r['duration_str']} | {r['title'][:55]}")
        print(f"    identity={r['identity_status']} score={r['match_score']} fetch={r['fetch_status']} captions={r['caption_source']} "
              f"words={r['word_count']} est_tokens={r['est_tokens']} visual={r['visual_dependency']}")
        if r["url"]:
            print(f"    {r['url']}")
        if r["fetch_error"]:
            print(f"    error: {r['fetch_error']}")
    status = {}
    for r in rows:
        key = f"{r['identity_status']}/{r['fetch_status']}"
        status[key] = status.get(key, 0) + 1
    print("status counts:", status)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--pilot", action="store_true")
    parser.add_argument("--tier", type=int, action="append", choices=[1, 2, 3])
    parser.add_argument("--all", action="store_true")
    parser.add_argument("--limit", type=int)
    parser.add_argument("--workers", type=int, default=1, choices=[1, 2])
    parser.add_argument("--cookies-from-browser", dest="cookies")
    parser.add_argument("--identity-only", action="store_true")
    parser.add_argument("--retry-failed", action="store_true")
    parser.add_argument("--reset-breaker", action="store_true")
    args = parser.parse_args()
    if not (args.pilot or args.tier or args.all):
        parser.error("choose --pilot, --tier N or --all")

    conn = connect()
    if args.reset_breaker:
        with conn:
            conn.execute("DELETE FROM kv WHERE key='breaker_open'")
    tripped = conn.execute("SELECT value FROM kv WHERE key='breaker_open'").fetchone()
    if tripped:
        print(f"Circuit breaker is open ({tripped['value']}). Wait, then re-run with --reset-breaker.")
        return 3

    clauses, params = [], []
    if args.pilot:
        clauses.append("t.pilot=1")
    if args.tier:
        clauses.append(f"t.tier IN ({','.join('?' * len(args.tier))})")
        params += args.tier
    where = ("WHERE " + " AND ".join(clauses)) if clauses else ""
    rows = conn.execute(f"""SELECT t.*, r.rec_id AS r_rec_id FROM talks t JOIN recordings r ON r.rec_id=t.primary_rec_id
                            {where} ORDER BY t.tier, t.priority_score DESC""", params).fetchall()
    todo = []
    for talk in rows:
        rec = dict(conn.execute("SELECT * FROM recordings WHERE rec_id=?", (talk["primary_rec_id"],)).fetchone())
        done_status = ("ok", "no_captions") if not args.retry_failed else ("ok", "no_captions")
        needs_identity = rec["identity_status"] in ("unresolved",) or (args.retry_failed and rec["identity_status"] == "needs_review")
        needs_fetch = rec["identity_status"] == "verified" and rec["fetch_status"] not in done_status and not args.identity_only
        if needs_identity or needs_fetch:
            todo.append((rec, dict(talk)))
    if args.limit:
        todo = todo[:args.limit]
    print(f"{len(rows)} talks in scope, {len(todo)} need work")
    breaker = Breaker(connect)
    paused = False
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        futures = {pool.submit(fetch_recording, rec, talk, breaker, args.cookies, True, not args.identity_only): (rec, talk)
                   for rec, talk in todo}
        for fut in as_completed(futures):
            rec, talk = futures[fut]
            res = fut.result()
            if res.get("rate_limited"):
                paused = True
                print(f"  PAUSED on {talk['talk_id']}: {res['rate_limited']}")
                continue
            apply_result(conn, res)
            ident = res.get("identity") or {}
            fetch = res.get("fetch") or {}
            print(f"  {talk['talk_id']} {talk['title'][:48]:48} id={ident.get('identity_status', rec['identity_status'])} "
                  f"score={ident.get('match_score', rec['match_score'])} fetch={fetch.get('fetch_status') or res.get('error', '-')}"
                  f" cap={fetch.get('caption_source', '-')}")
    flagged = export_needs_review(conn)
    print(f"needs_review rows exported: {flagged} -> data/needs_review.csv")
    report(conn, where, params)
    if paused or breaker.open:
        print("\nCIRCUIT BREAKER OPEN: stopped after 3 consecutive 429/bot-check responses. Re-run later with --reset-breaker "
              "(consider --cookies-from-browser <browser>).")
        return 3
    return 0


if __name__ == "__main__":
    sys.exit(main())
