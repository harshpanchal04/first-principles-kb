#!/usr/bin/env python3.12
"""Visual knowledge and active-recall web app. Standard library only (imports study.py for the SRS logic).

  python3.12 app.py [--port 8765]   then open http://localhost:8765

Reads kb/ (cards, pillars, synthesis) and data/concept_graph.json + data/prereq_graph.json.
Writes only data/mastery.db. Mermaid.js loads from a CDN; without network the diagrams show as code.
"""
import argparse
import json
import re
import sqlite3
import sys
import threading
import urllib.parse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import study

ROOT = Path(__file__).resolve().parent
KB = ROOT / "kb"
DATA = ROOT / "data"
PENDING: Dict[str, str] = {}
PENDING_LOCK = threading.Lock()
HEADER_RE = re.compile(r"\*\*([^*:]+):\*\*\s*([^|]*?)\s*(?=\||$)")


def read_json(path: Path, default: Any) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return default


def parse_card_header(text: str) -> Dict[str, str]:
    lines = text.splitlines()
    out: Dict[str, str] = {"title": lines[0][2:].strip() if lines and lines[0].startswith("# ") else ""}
    for line in lines[1:8]:
        if line.startswith("**Speaker:**"):
            for key, value in HEADER_RE.findall(line):
                out[key.strip()] = value.strip()
    thesis = re.search(r"^> \*\*Core Thesis:\*\*\s*(.+)$", text, flags=re.M)
    out["thesis"] = thesis.group(1).strip() if thesis else ""
    return out


def video_urls() -> Dict[str, str]:
    path = DATA / "pipeline.db"
    urls: Dict[str, str] = {}
    if path.exists():
        conn = sqlite3.connect(path)
        for talk_id, url in conn.execute("SELECT t.talk_id, r.url FROM talks t JOIN recordings r ON r.rec_id=t.primary_rec_id WHERE r.url IS NOT NULL"):
            urls[talk_id] = url
        conn.close()
    return urls


def tier_map() -> Dict[str, int]:
    path = DATA / "pipeline.db"
    if not path.exists():
        return {}
    conn = sqlite3.connect(path)
    tiers = {row[0]: row[1] for row in conn.execute("SELECT talk_id, tier FROM talks")}
    conn.close()
    return tiers


def build_index() -> Dict[str, Any]:
    graph = study.load_graph()
    prereq = read_json(DATA / "prereq_graph.json", {"edges": []})
    urls = video_urls()
    conn = study.connect_mastery()
    cards = study.load_all_cards()
    study.sync_cards(conn, cards)
    mastery = study.pillar_progress(conn, cards, graph)
    conn.close()
    talks = []
    tiers = tier_map()
    for path in sorted((KB / "01_talks").glob("*.md")):
        talk_id = path.name.split("_", 1)[0]
        if tiers and tiers.get(talk_id) != 1:
            continue
        head = parse_card_header(path.read_text(encoding="utf-8"))
        talks.append({"talk_id": talk_id, "path": f"kb/01_talks/{path.name}", "title": head.get("title", path.stem),
                      "speaker": head.get("Speaker", ""), "duration": head.get("Duration", ""),
                      "schema": head.get("Schema", ""), "regime": head.get("System Regime", ""),
                      "visual": head.get("Visual Dependency", ""), "thesis": head.get("thesis", ""),
                      "url": urls.get(talk_id, ""), "pillars": graph["talk_pillars"].get(talk_id, [])})
    pillars = []
    for pillar in graph["pillars"]:
        chapter = next(iter((KB / "02_pillars").glob(f"{pillar['id']}_*.md")), None)
        pillars.append({"id": pillar["id"], "slug": pillar.get("slug", ""), "title": pillar["title"],
                        "summary": pillar.get("summary", ""), "talks": [t["talk_id"] for t in pillar.get("talks", [])],
                        "chapter": f"kb/02_pillars/{chapter.name}" if chapter else None,
                        "mastery": mastery.get(pillar["id"], {}),
                        "prereqs": [a for a, b in prereq.get("edges", []) if b == pillar["id"]]})
    docs = []
    for rel, label in [("kb/00_START_HERE.md", "Topological Roadmap"), ("kb/03_synthesis/PRINCIPLE_LIBRARY.md", "Principle Library"),
                       ("kb/03_synthesis/CROSS_DOMAIN_HYPOTHESES.md", "Cross-Domain Hypotheses")]:
        if (ROOT / rel).exists():
            docs.append({"path": rel, "title": label})
    return {"talks": talks, "pillars": pillars, "docs": docs, "talkUrls": urls, "edges": prereq.get("edges", [])}


def safe_doc(rel: str) -> Optional[Path]:
    try:
        path = (ROOT / rel).resolve()
        kb = KB.resolve()
    except OSError:
        return None
    if kb not in path.parents or path.suffix != ".md" or not path.is_file():
        return None
    if "retrieval" in path.relative_to(kb).parts:
        return None
    return path


_SEARCH_CACHE: Dict[str, Any] = {"stamp": None, "docs": []}


def search_docs(query: str) -> List[Dict[str, Any]]:
    files = [p for p in KB.rglob("*.md") if "retrieval" not in p.relative_to(KB).parts]
    stamp = max((p.stat().st_mtime for p in files), default=0)
    if _SEARCH_CACHE["stamp"] != stamp:
        _SEARCH_CACHE["docs"] = [(p, p.read_text(encoding="utf-8")) for p in files]
        _SEARCH_CACHE["stamp"] = stamp
    terms = [t for t in re.findall(r"\w+", query.lower()) if len(t) > 1]
    if not terms:
        return []
    results = []
    for path, text in _SEARCH_CACHE["docs"]:
        low = text.lower()
        score = sum(low.count(t) for t in terms)
        if score == 0 or not all(t in low for t in terms):
            continue
        pos = low.find(terms[0])
        snippet = " ".join(text[max(0, pos - 70):pos + 130].split())
        title = text.splitlines()[0].lstrip("# ").strip() if text else path.stem
        results.append({"path": str(path.relative_to(ROOT)), "title": title, "snippet": snippet, "score": score})
    results.sort(key=lambda r: -r["score"])
    return results[:25]


def visible_cards() -> Dict[str, Dict[str, Any]]:
    """Cards whose talk card is shown in the app (Tier 1), plus pillar drills."""
    tiers = tier_map()
    cards = study.load_all_cards()
    if not tiers:
        return cards
    return {q: c for q, c in cards.items() if c["source"] == "pillar" or tiers.get(c["ref"]) == 1}


def build_static(out_dir: Path) -> None:
    """Write a self-contained site (index.html + data.json) for GitHub Pages. Holds no personal progress."""
    index = build_index()
    for pillar in index["pillars"]:
        pillar["mastery"] = {}
    shown = {t["talk_id"] for t in index["talks"]}
    docs: Dict[str, str] = {}
    for path in sorted(KB.rglob("*.md")):
        parts = path.relative_to(KB).parts
        if parts[0] in ("retrieval", "01_archive"):
            continue
        if parts[0] == "01_talks" and path.name.split("_", 1)[0] not in shown:
            continue
        docs[str(path.relative_to(ROOT))] = path.read_text(encoding="utf-8")
    cards = visible_cards()
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "data.json").write_text(json.dumps({"index": index, "docs": docs, "cards": cards}, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    (out_dir / "index.html").write_text(PAGE.replace("var STATIC = false;", "var STATIC = true;", 1), encoding="utf-8")
    (out_dir / ".nojekyll").write_text("", encoding="utf-8")
    print(f"static site written to {out_dir}: {len(docs)} docs, {len(cards)} cards")


def recall_cards(scope: str) -> List[Dict[str, Any]]:
    conn = study.connect_mastery()
    cards = visible_cards()
    study.sync_cards(conn, cards)
    state = {r["q_id"]: r for r in conn.execute("SELECT * FROM cards").fetchall()}
    conn.close()
    kind, _, ref = scope.partition(":")
    chosen = []
    for q_id, card in cards.items():
        if kind == "talk" and not (card["source"] == "talk" and card["ref"] == ref):
            continue
        if kind == "pillar" and ref not in card["pillars"]:
            continue
        row = state[q_id]
        is_due = row["due"] <= study.today().isoformat()
        chosen.append({"q_id": q_id, "prompt": card["prompt"], "type": card["type"], "difficulty": card["difficulty"],
                       "source": card["source"], "ref": card["ref"], "idx": row["idx"], "due": row["due"], "is_due": is_due})
    chosen.sort(key=lambda c: (not c["is_due"], c["source"] != "pillar", c["q_id"]))
    if kind == "all":
        chosen = [c for c in chosen if c["is_due"]][:20]
    return chosen


def reveal_rubric(q_id: str) -> Optional[Dict[str, Any]]:
    card = study.load_all_cards().get(q_id)
    if not card:
        return None
    urls = video_urls()
    links = []
    for stamp in card.get("timestamps", []):
        match = re.fullmatch(r"\[(\d+):(\d{2})\]", stamp)
        url = urls.get(card["ref"]) if card["source"] == "talk" else None
        links.append({"label": stamp, "href": f"{url}&t={int(match.group(1)) * 60 + int(match.group(2))}s" if (url and match) else None})
    return {"key_points": card["key_points"], "common_traps": card["common_traps"], "timestamps": links,
            "sources": card.get("sources", "")}


class Handler(BaseHTTPRequestHandler):
    server_version = "HackerTubeKB/1.0"

    def log_message(self, fmt: str, *args: Any) -> None:
        if args and str(args[1]).startswith(("4", "5")):
            sys.stderr.write("%s - %s\n" % (self.address_string(), fmt % args))

    def send_json(self, payload: Any, status: int = 200) -> None:
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self) -> None:
        parsed = urllib.parse.urlparse(self.path)
        query = urllib.parse.parse_qs(parsed.query)
        route = parsed.path
        try:
            if route == "/":
                body = PAGE.encode("utf-8")
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)
            elif route == "/api/index":
                self.send_json(build_index())
            elif route == "/api/doc":
                path = safe_doc(query.get("path", [""])[0])
                if not path:
                    self.send_json({"error": "not found"}, 404)
                else:
                    self.send_json({"path": str(path.relative_to(ROOT)), "markdown": path.read_text(encoding="utf-8")})
            elif route == "/api/search":
                self.send_json({"results": search_docs(query.get("q", [""])[0])})
            elif route == "/api/graph":
                self.send_json({"graph": read_json(DATA / "concept_graph.json", {"pillars": []}),
                                "prereq": read_json(DATA / "prereq_graph.json", {"edges": []})})
            elif route == "/api/recall":
                self.send_json({"cards": recall_cards(query.get("scope", ["all"])[0])})
            elif route == "/api/mastery":
                conn = study.connect_mastery()
                cards = study.load_all_cards()
                study.sync_cards(conn, cards)
                data = study.pillar_progress(conn, cards, study.load_graph())
                conn.close()
                self.send_json(data)
            else:
                self.send_json({"error": "not found"}, 404)
        except Exception as exc:  # keep the server alive; report to the client
            self.send_json({"error": f"{type(exc).__name__}: {exc}"}, 500)

    def do_POST(self) -> None:
        length = int(self.headers.get("Content-Length") or 0)
        try:
            payload = json.loads(self.rfile.read(length) or b"{}")
        except ValueError:
            self.send_json({"error": "bad json"}, 400)
            return
        route = urllib.parse.urlparse(self.path).path
        try:
            if route == "/api/answer":
                q_id = str(payload.get("q_id", ""))
                answer = str(payload.get("answer", "")).strip()
                if len(answer) < 5:
                    self.send_json({"error": "type an answer first"}, 400)
                    return
                rubric = reveal_rubric(q_id)
                if rubric is None:
                    self.send_json({"error": "unknown question"}, 404)
                    return
                with PENDING_LOCK:
                    PENDING[q_id] = answer
                self.send_json(rubric)
            elif route == "/api/grade":
                q_id = str(payload.get("q_id", ""))
                with PENDING_LOCK:
                    answer = PENDING.pop(q_id, None)
                if answer is None:
                    self.send_json({"error": "submit an answer before grading"}, 400)
                    return
                grade = str(payload.get("grade", ""))
                conn = study.connect_mastery()
                result = study.apply_grade(conn, q_id, grade, answer)
                conn.close()
                self.send_json(result)
            else:
                self.send_json({"error": "not found"}, 404)
        except ValueError as exc:
            self.send_json({"error": str(exc)}, 400)
        except Exception as exc:
            self.send_json({"error": f"{type(exc).__name__}: {exc}"}, 500)


PAGE = r"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>HackerTube Knowledge Base</title>
<style>
:root{--bg:#fbfaf7;--panel:#f2f0ea;--ink:#1d2127;--muted:#667085;--line:#ddd9cf;--accent:#2f6fed;--accent-ink:#fff;--ok:#2e7d32;--warn:#b26a00;--bad:#c0392b;--code:#ecebe5;--quote:#e9eefb;--note:#fff4dc}
:root[data-theme=dark]{--bg:#14171c;--panel:#1b2027;--ink:#e6e8eb;--muted:#9aa4b2;--line:#2c333d;--accent:#6ea0ff;--accent-ink:#0b1220;--ok:#6fcf7a;--warn:#f0b35a;--bad:#ff7b6b;--code:#232a33;--quote:#1d2740;--note:#2b2515}
@media (prefers-color-scheme:dark){:root:not([data-theme=light]){--bg:#14171c;--panel:#1b2027;--ink:#e6e8eb;--muted:#9aa4b2;--line:#2c333d;--accent:#6ea0ff;--accent-ink:#0b1220;--ok:#6fcf7a;--warn:#f0b35a;--bad:#ff7b6b;--code:#232a33;--quote:#1d2740;--note:#2b2515}}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.65 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif}
#app{display:grid;grid-template-columns:320px minmax(0,1fr) 0;height:100vh;height:100dvh}
#app.drawer-open{grid-template-columns:320px minmax(0,1fr) 400px}
aside{background:var(--panel);border-right:1px solid var(--line);overflow-y:auto;padding:14px}
#drawer{background:var(--panel);border-left:1px solid var(--line);overflow-y:auto;padding:0;display:none}
#app.drawer-open #drawer{display:block;padding:14px}
main{overflow-y:auto;padding:28px 32px 80px}
#doc{max-width:68ch;margin:0 auto}
h1{font-size:1.7rem;line-height:1.25;margin:.2em 0 .4em}
h2{font-size:1.25rem;margin:1.8em 0 .5em;padding-top:.4em;border-top:1px solid var(--line)}
h3{font-size:1.05rem;margin:1.4em 0 .4em}
a{color:var(--accent)}
code{background:var(--code);padding:.1em .35em;border-radius:4px;font-size:.9em}
pre{background:var(--code);padding:12px;border-radius:8px;overflow:auto;font-size:.85rem}
pre.mermaid{background:transparent;text-align:center;padding:4px}
pre.mermaid.nofallback{background:var(--code);text-align:left}
blockquote{margin:1em 0;padding:.6em 1em;background:var(--quote);border-left:4px solid var(--accent);border-radius:0 8px 8px 0}
blockquote.note{background:var(--note);border-left-color:var(--warn);font-size:.92rem}
table{border-collapse:collapse;width:100%;margin:1em 0;font-size:.92rem}
th,td{border:1px solid var(--line);padding:6px 9px;vertical-align:top;text-align:left}
th{background:var(--panel)}
details{border:1px solid var(--line);border-radius:8px;padding:6px 12px;margin:1.4em 0;background:var(--panel)}
summary{cursor:pointer}
a.ts{font-variant-numeric:tabular-nums;text-decoration:none;background:var(--code);padding:0 .3em;border-radius:4px;font-size:.85em;white-space:nowrap}
a.ts:hover{background:var(--accent);color:var(--accent-ink)}
span.ts{color:var(--muted);font-size:.85em}
.predict .pm-hide{filter:blur(7px);cursor:pointer;user-select:none;transition:filter .2s}
.predict .pm-hide::after{content:"";}
.pm-hint{display:none;color:var(--warn);font-size:.85rem;margin:.3em 0}
.predict .pm-hint{display:block}
.toolbar{display:flex;gap:8px;flex-wrap:wrap;align-items:center;margin:0 auto 14px;max-width:68ch}
button,select,input,textarea{font:inherit;color:var(--ink);background:var(--bg);border:1px solid var(--line);border-radius:6px;padding:5px 9px}
button{cursor:pointer}
button.primary{background:var(--accent);color:var(--accent-ink);border-color:var(--accent)}
button:disabled{opacity:.5;cursor:not-allowed}
button.on{background:var(--accent);color:var(--accent-ink)}
.nav h4{margin:16px 0 6px;font-size:.78rem;text-transform:uppercase;letter-spacing:.06em;color:var(--muted)}
.nav a.item{display:block;padding:5px 8px;border-radius:6px;text-decoration:none;color:var(--ink);font-size:.9rem;line-height:1.35}
.nav a.item:hover,.nav a.item.active{background:var(--code)}
.nav .meta{color:var(--muted);font-size:.75rem}
.bar{height:5px;background:var(--code);border-radius:3px;margin-top:3px;overflow:hidden}
.bar>i{display:block;height:100%;background:var(--ok)}
.filters{display:grid;grid-template-columns:1fr 1fr;gap:6px;margin:6px 0}
.filters select{width:100%;font-size:.8rem;padding:3px 5px}
#search{width:100%}
.q{border:1px solid var(--line);border-radius:8px;padding:10px;margin:10px 0;background:var(--bg)}
.q textarea{width:100%;min-height:90px;margin:8px 0}
.q .tag{font-size:.72rem;color:var(--muted)}
.rubric{border-top:1px dashed var(--line);margin-top:8px;padding-top:6px;font-size:.9rem}
.grades{display:flex;gap:6px;margin-top:8px}
.grades button{flex:1}
.done{opacity:.6}
.badge{display:inline-block;font-size:.7rem;padding:1px 6px;border-radius:9px;background:var(--code);color:var(--muted);margin-right:4px}
#mapwrap svg{width:100%;height:auto;max-height:78vh}
#mapwrap text{fill:var(--ink);font-size:11px}
.small{font-size:.82rem;color:var(--muted)}
.tablewrap{overflow-x:auto;margin:1em 0}.tablewrap table{margin:0}
#topbar{display:none}
.close-drawer{float:right}
img,svg{max-width:100%}
@media (max-width:900px){
  #app,#app.drawer-open{display:block;height:auto}
  #topbar{display:flex;position:sticky;top:0;z-index:20;gap:8px;align-items:center;padding:8px 12px;background:var(--panel);border-bottom:1px solid var(--line)}
  #topbar button{min-height:40px;padding:6px 14px}
  aside{display:none;position:fixed;top:57px;left:0;right:0;bottom:0;z-index:30;border-right:0;padding:14px;-webkit-overflow-scrolling:touch}
  body.nav-open aside{display:block}
  body.nav-open{overflow:hidden}
  main{padding:14px 14px 90px;overflow:visible}
  h1{font-size:1.45rem}
  #app.drawer-open #drawer{position:fixed;top:57px;left:0;right:0;bottom:0;z-index:40;display:block;overflow-y:auto;padding:14px;border-left:0}
  .toolbar button{min-height:40px}
  .nav a.item{padding:10px 8px}
  button,select,input,textarea{font-size:16px}
  .tablewrap table{min-width:560px}
  .filters{grid-template-columns:1fr}
  .grades button{min-height:44px}
}
</style>
</head>
<body>
<div id="topbar"><button id="menu" aria-label="Open menu">Menu</button><strong style="flex:1">HackerTube KB</strong><button id="recall2">Recall</button></div>
<div id="app">
  <aside class="nav" id="nav">
    <div style="display:flex;justify-content:space-between;align-items:center"><strong>HackerTube KB</strong><button id="theme" title="Toggle theme">Theme</button></div>
    <input id="search" type="search" placeholder="Search everything" style="margin-top:10px">
    <div id="results"></div>
    <div id="navbody"></div>
  </aside>
  <main>
    <div class="toolbar" id="toolbar">
      <button id="predict" title="Blur the answers until you click them">Diagnose First (Prediction Mode)</button>
      <button id="recalltoggle">Active Recall</button>
      <span class="small" id="crumb"></span>
    </div>
    <div id="doc"><p class="small">Loading...</p></div>
  </main>
  <section id="drawer"></section>
</div>
<script>
"use strict";
var STATIC = false;
var S = {index: null, path: null, scope: "all", predict: false, filters: {pillar: "", schema: "", regime: "", visual: ""}};
function $(s){return document.querySelector(s);}
function esc(s){return String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/"/g,"&quot;");}
function api(path, body){
  if(STATIC){ return staticApi(path, body); }
  var opts = body ? {method:"POST", headers:{"Content-Type":"application/json"}, body:JSON.stringify(body)} : {};
  return fetch(path, opts).then(function(r){return r.json().then(function(j){ if(!r.ok){ throw new Error(j.error || r.status); } return j; });});
}
/*STATIC-BEGIN*/
var STATIC_DATA = null, PENDING = {}, INTERVALS = [1, 3, 7, 21, 60];
function pad2(n){ return (n < 10 ? "0" : "") + n; }
function dateStr(offset){ var d = new Date(); d.setDate(d.getDate() + offset); return d.getFullYear() + "-" + pad2(d.getMonth() + 1) + "-" + pad2(d.getDate()); }
function loadState(){ try { return JSON.parse(localStorage.getItem("kb-mastery") || "{}"); } catch(e) { return {}; } }
function saveState(st){ try { localStorage.setItem("kb-mastery", JSON.stringify(st)); } catch(e) {} }
function loadStatic(){
  if(STATIC_DATA){ return Promise.resolve(STATIC_DATA); }
  return fetch("data.json").then(function(r){ if(!r.ok){ throw new Error("data.json " + r.status); } return r.json(); }).then(function(d){ STATIC_DATA = d; return d; });
}
function staticMastery(d){
  var st = loadState(), t = dateStr(0), out = {};
  d.index.pillars.forEach(function(p){
    var ids = Object.keys(d.cards).filter(function(q){ return d.cards[q].pillars.indexOf(p.id) >= 0; });
    var score = 0, seen = 0, due = 0;
    ids.forEach(function(q){ var s = st[q], idx = s ? s.idx : -1; score += Math.min(idx + 1, 5) / 5; if(idx >= 0){ seen++; } if(!s || s.due <= t){ due++; } });
    out[p.id] = {title: p.title, cards: ids.length, seen: seen, due: due, mastery: ids.length ? Math.round(score / ids.length * 1000) / 1000 : 0};
  });
  return out;
}
function staticSearch(d, query){
  var terms = (query.toLowerCase().match(/\w+/g) || []).filter(function(t){ return t.length > 1; }), res = [];
  if(!terms.length){ return []; }
  Object.keys(d.docs).forEach(function(path){
    var text = d.docs[path], low = text.toLowerCase(), score = 0, ok = true;
    terms.forEach(function(t){ var c = low.split(t).length - 1; if(!c){ ok = false; } score += c; });
    if(!ok){ return; }
    var pos = low.indexOf(terms[0]);
    res.push({path: path, title: text.split("\n")[0].replace(/^#+\s*/, ""), snippet: text.slice(Math.max(0, pos - 70), pos + 130).replace(/\s+/g, " "), score: score});
  });
  res.sort(function(a, b){ return b.score - a.score; });
  return res.slice(0, 25);
}
function staticApi(path, body){
  return loadStatic().then(function(d){
    var u = new URL(path, "http://x"), route = u.pathname, q = u.searchParams;
    if(route === "/api/index"){
      var idx = JSON.parse(JSON.stringify(d.index)), m = staticMastery(d);
      idx.pillars.forEach(function(p){ p.mastery = m[p.id]; });
      return idx;
    }
    if(route === "/api/doc"){
      var md = d.docs[q.get("path")];
      if(md === undefined){ throw new Error("not found"); }
      return {path: q.get("path"), markdown: md};
    }
    if(route === "/api/search"){ return {results: staticSearch(d, q.get("q") || "")}; }
    if(route === "/api/recall"){
      var scope = q.get("scope") || "all", kind = scope.split(":")[0], ref = scope.split(":")[1], st = loadState(), t = dateStr(0), cards = [];
      Object.keys(d.cards).forEach(function(id){
        var c = d.cards[id];
        if(kind === "talk" && !(c.source === "talk" && c.ref === ref)){ return; }
        if(kind === "pillar" && c.pillars.indexOf(ref) < 0){ return; }
        var s = st[id] || {idx: -1, due: t};
        cards.push({q_id: id, prompt: c.prompt, type: c.type, difficulty: c.difficulty, source: c.source, ref: c.ref, idx: s.idx, due: s.due, is_due: s.due <= t});
      });
      cards.sort(function(a, b){ return (a.is_due === b.is_due ? 0 : a.is_due ? -1 : 1) || ((a.source === "pillar") === (b.source === "pillar") ? 0 : a.source === "pillar" ? -1 : 1) || (a.q_id < b.q_id ? -1 : 1); });
      if(kind === "all"){ cards = cards.filter(function(c){ return c.is_due; }).slice(0, 20); }
      return {cards: cards};
    }
    if(route === "/api/answer"){
      var c2 = d.cards[body.q_id], ans = String(body.answer || "").trim();
      if(ans.length < 5){ throw new Error("type an answer first"); }
      if(!c2){ throw new Error("unknown question"); }
      PENDING[body.q_id] = ans;
      var url = c2.source === "talk" ? d.index.talkUrls[c2.ref] : null;
      var links = (c2.timestamps || []).map(function(s){
        var mm = s.match(/^\[(\d+):(\d{2})\]$/);
        return {label: s, href: (url && mm) ? url + "&t=" + (parseInt(mm[1], 10) * 60 + parseInt(mm[2], 10)) + "s" : null};
      });
      return {key_points: c2.key_points, common_traps: c2.common_traps, timestamps: links, sources: c2.sources || ""};
    }
    if(route === "/api/grade"){
      if(PENDING[body.q_id] === undefined){ throw new Error("submit an answer before grading"); }
      delete PENDING[body.q_id];
      var st2 = loadState(), s2 = st2[body.q_id] || {idx: -1, reps: 0, lapses: 0}, idx2 = s2.idx, days;
      if(body.grade === "again"){ if(idx2 >= 0){ s2.lapses = (s2.lapses || 0) + 1; } idx2 = 0; days = 0; }
      else if(body.grade === "hard"){ idx2 = Math.max(idx2, 0); days = INTERVALS[idx2]; }
      else if(body.grade === "good"){ idx2 = Math.min(idx2 + 1, 4); days = INTERVALS[idx2]; }
      else if(body.grade === "easy"){ idx2 = Math.min(idx2 + 2, 4); days = INTERVALS[idx2]; }
      else { throw new Error("unknown grade"); }
      s2.idx = idx2; s2.due = dateStr(days); s2.reps = (s2.reps || 0) + 1;
      st2[body.q_id] = s2; saveState(st2);
      return {q_id: body.q_id, idx: idx2, due: s2.due, interval_days: days};
    }
    throw new Error("not found");
  });
}
/*STATIC-END*/
function resolvePath(base, rel){
  var parts = base.split("/"); parts.pop();
  rel.split("/").forEach(function(p){ if(p===".."){parts.pop();} else if(p!=="."){parts.push(p);} });
  return parts.join("/");
}
/* ---------- markdown ---------- */
var TS_RE = /\[(\d{1,3}):([0-5]\d)\]/g;
function tsLink(m1, m2, url){
  var label = "[" + m1 + ":" + m2 + "]";
  if(!url){ return '<span class="ts">' + label + '</span>'; }
  var secs = parseInt(m1,10)*60 + parseInt(m2,10);
  var sep = url.indexOf("?") >= 0 ? "&" : "?";
  return '<a class="ts" target="_blank" rel="noopener" href="' + esc(url) + sep + 't=' + secs + 's">' + label + '</a>';
}
function inline(text, ctx){
  var holds = [];
  function hold(html){ holds.push(html); return "\u0000" + (holds.length-1) + "\u0000"; }
  var s = esc(text);
  s = s.replace(/`([^`]+)`/g, function(_, c){ return hold("<code>" + c + "</code>"); });
  s = s.replace(/\[([^\]]+)\]\(([^)\s]+)\)/g, function(_, label, href){
    href = href.replace(/&amp;/g,"&");
    var internal = href.match(/(^|\/)(\d{2}_[^\/]+\.md|[0-9a-f]{10}_[^\/]+\.md|[A-Z0-9_]+\.md)$/) || /\.md$/.test(href);
    if(internal){
      var target = resolvePath(ctx.path || "kb/x.md", href);
      var m = target.match(/01_talks\/([0-9a-f]{10})_/);
      if(m && S.index && S.index.talkUrls[m[1]]){ ctx.cur = S.index.talkUrls[m[1]]; }
      return hold('<a href="#/' + esc(target) + '" data-doc="' + esc(target) + '">' + label + '</a>');
    }
    return hold('<a href="' + esc(href) + '" target="_blank" rel="noopener">' + label + '</a>');
  });
  s = s.replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>");
  s = s.replace(/(^|[^*\w])\*([^*\s][^*]*)\*/g, "$1<em>$2</em>");
  s = s.replace(TS_RE, function(_, a, b){ return hold(tsLink(a, b, ctx.cur || ctx.docUrl)); });
  return s.replace(/\u0000(\d+)\u0000/g, function(_, i){ return holds[+i]; });
}
function splitRow(line){ return line.trim().replace(/^\|/,"").replace(/\|$/,"").split("|").map(function(c){return c.trim();}); }
function renderMarkdown(md, ctx){
  var lines = md.replace(/\r/g,"").split("\n"), out = [], i = 0;
  while(i < lines.length){
    var line = lines[i];
    var fence = line.match(/^```\s*(\w*)/);
    if(fence){
      var code = []; i++;
      while(i < lines.length && !/^```/.test(lines[i])){ code.push(lines[i]); i++; }
      i++;
      if(fence[1] === "mermaid"){ out.push('<pre class="mermaid">' + esc(code.join("\n")) + '</pre>'); }
      else { out.push("<pre><code>" + esc(code.join("\n")) + "</code></pre>"); }
      continue;
    }
    if(/^\s*<\/?(details|summary)/.test(line)){ out.push(line); i++; continue; }
    if(/^\s*$/.test(line)){ i++; continue; }
    var h = line.match(/^(#{1,6})\s+(.*)$/);
    if(h){ ctx.cur = null; out.push("<h" + h[1].length + ">" + inline(h[2], ctx) + "</h" + h[1].length + ">"); i++; continue; }
    if(/^---+\s*$/.test(line)){ out.push("<hr>"); i++; continue; }
    if(/^\s*\|/.test(line) && i+1 < lines.length && /^\s*\|[\s:|-]+\|?\s*$/.test(lines[i+1])){
      var head = splitRow(line); i += 2; var rows = [];
      while(i < lines.length && /^\s*\|/.test(lines[i])){ rows.push(splitRow(lines[i])); i++; }
      var t = "<div class='tablewrap'><table><thead><tr>" + head.map(function(c){ ctx.cur = null; return "<th>" + inline(c, ctx) + "</th>"; }).join("") + "</tr></thead><tbody>";
      rows.forEach(function(r){ ctx.cur = null; t += "<tr>" + r.map(function(c){ return "<td>" + inline(c, ctx) + "</td>"; }).join("") + "</tr>"; });
      out.push(t + "</tbody></table></div>"); continue;
    }
    if(/^>/.test(line)){
      var q = [];
      while(i < lines.length && /^>/.test(lines[i])){ q.push(lines[i].replace(/^>\s?/,"")); i++; }
      var body = q.join(" ");
      ctx.cur = null;
      var cls = /Extractor Note/.test(body) ? ' class="note"' : "";
      out.push("<blockquote" + cls + ">" + inline(body, ctx) + "</blockquote>"); continue;
    }
    var li = line.match(/^(\s*)([-*]|\d+\.)\s+(.*)$/);
    if(li){
      var ordered = /\d/.test(li[2]), items = [];
      while(i < lines.length){
        var m = lines[i].match(/^(\s*)([-*]|\d+\.)\s+(.*)$/);
        if(m){ items.push({indent: m[1].length, text: m[3]}); i++; }
        else if(/^\s{2,}\S/.test(lines[i]) && items.length){ items[items.length-1].text += " " + lines[i].trim(); i++; }
        else { break; }
      }
      var html = ordered ? "<ol>" : "<ul>";
      items.forEach(function(it){ ctx.cur = null; html += '<li' + (it.indent >= 2 ? ' style="margin-left:1.2em"' : "") + '>' + inline(it.text, ctx) + "</li>"; });
      out.push(html + (ordered ? "</ol>" : "</ul>")); continue;
    }
    var para = [line]; i++;
    while(i < lines.length && !/^\s*$/.test(lines[i]) && !/^(#{1,6}\s|```|>|\s*\||\s*([-*]|\d+\.)\s|\s*<\/?(details|summary))/.test(lines[i])){ para.push(lines[i]); i++; }
    ctx.cur = null;
    out.push("<p>" + inline(para.join(" "), ctx) + "</p>");
  }
  return out.join("\n");
}
/* ---------- document view ---------- */
function applyPredictionMarkup(root){
  root.querySelectorAll("table").forEach(function(tb){
    var ths = Array.prototype.map.call(tb.querySelectorAll("th"), function(t){return t.textContent;});
    var col = ths.findIndex(function(t){ return /First-Principles Reality/.test(t); });
    if(col < 0){ return; }
    tb.querySelectorAll("tbody tr").forEach(function(tr){ var td = tr.children[col]; if(td){ td.classList.add("pm-hide"); } });
  });
  root.querySelectorAll("h2").forEach(function(h){
    if(!/Core Mechanics/.test(h.textContent)){ return; }
    var wrap = document.createElement("div"); wrap.className = "pm-hide";
    var hint = document.createElement("div"); hint.className = "pm-hint"; hint.textContent = "Predict the mechanism first, then click the blurred block to reveal it.";
    h.parentNode.insertBefore(hint, h.nextSibling);
    var n = hint.nextSibling;
    while(n && !(n.nodeType === 1 && n.tagName === "H2")){ var nx = n.nextSibling; wrap.appendChild(n); n = nx; }
    hint.parentNode.insertBefore(wrap, n);
  });
  root.addEventListener("click", function(e){
    var el = e.target.closest(".pm-hide");
    if(el && document.body.classList.contains("predict")){ el.classList.remove("pm-hide"); e.preventDefault(); }
  }, true);
}
var mermaidTimer = null;
function runMermaid(){
  var nodes = document.querySelectorAll("pre.mermaid");
  if(!nodes.length){ return; }
  function go(){
    try {
      var dark = document.documentElement.getAttribute("data-theme") === "dark" || (!document.documentElement.getAttribute("data-theme") && window.matchMedia("(prefers-color-scheme: dark)").matches);
      window.mermaid.initialize({startOnLoad:false, theme: dark ? "dark" : "default", securityLevel:"strict"});
      window.mermaid.run({nodes: nodes, suppressErrors: true});
    } catch(e) { nodes.forEach(function(n){ n.classList.add("nofallback"); }); }
  }
  if(window.mermaid){ go(); return; }
  clearTimeout(mermaidTimer);
  var tries = 0;
  mermaidTimer = setInterval(function(){
    tries++;
    if(window.mermaid){ clearInterval(mermaidTimer); go(); }
    else if(tries > 20){ clearInterval(mermaidTimer); nodes.forEach(function(n){ n.classList.add("nofallback"); }); }
  }, 250);
}
function openDoc(path){
  S.path = path;
  if(location.hash !== "#/" + path){ history.pushState(null, "", "#/" + path); }
  $("#doc").innerHTML = '<p class="small">Loading...</p>';
  api("/api/doc?path=" + encodeURIComponent(path)).then(function(d){
    var talkMatch = path.match(/01_talks\/([0-9a-f]{10})_/);
    var pillarMatch = path.match(/02_pillars\/(\d{2})_/);
    var ctx = {path: path, cur: null, docUrl: talkMatch ? (S.index.talkUrls[talkMatch[1]] || "") : ""};
    $("#doc").innerHTML = renderMarkdown(d.markdown, ctx);
    S.scope = talkMatch ? "talk:" + talkMatch[1] : pillarMatch ? "pillar:" + pillarMatch[1] : "all";
    $("#crumb").textContent = path.replace(/^kb\//, "");
    if(talkMatch){ applyPredictionMarkup($("#doc")); }
    document.body.classList.toggle("predict", S.predict && !!talkMatch);
    $("#predict").style.display = talkMatch ? "" : "none";
    $("main").scrollTop = 0; window.scrollTo(0, 0); document.body.classList.remove("nav-open");
    runMermaid();
    renderNav();
    if($("#app").classList.contains("drawer-open")){ loadRecall(); }
  }).catch(function(e){ $("#doc").innerHTML = '<p>Could not load: ' + esc(e.message) + '</p>'; });
}
function openMap(){
  S.path = "#map"; history.pushState(null, "", "#/map");
  $("#crumb").textContent = "Concept map"; $("#predict").style.display = "none"; document.body.classList.remove("predict");
  var idx = S.index, n = idx.pillars.length;
  if(!n){ $("#doc").innerHTML = "<p>The concept graph is not built yet.</p>"; return; }
  var W = 760, H = 640, cx = W/2, cy = H/2, R = 235, pos = {};
  idx.pillars.forEach(function(p, k){ var a = -Math.PI/2 + 2*Math.PI*k/n; pos[p.id] = {x: cx + R*Math.cos(a), y: cy + R*Math.sin(a)}; });
  var svg = '<svg viewBox="0 0 ' + W + ' ' + H + '"><defs><marker id="arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="currentColor" opacity=".55"/></marker></defs>';
  idx.edges.forEach(function(e){ var a = pos[e[0]], b = pos[e[1]]; if(!a || !b){ return; }
    var dx = b.x-a.x, dy = b.y-a.y, d = Math.sqrt(dx*dx+dy*dy) || 1, ux = dx/d, uy = dy/d;
    svg += '<line x1="' + (a.x+ux*34) + '" y1="' + (a.y+uy*34) + '" x2="' + (b.x-ux*38) + '" y2="' + (b.y-uy*38) + '" stroke="currentColor" stroke-opacity=".45" marker-end="url(#arr)"/>'; });
  idx.pillars.forEach(function(p){
    var q = pos[p.id], m = (p.mastery && p.mastery.mastery) || 0, r = 26 + Math.min(p.talks.length, 12);
    svg += '<g style="cursor:pointer" data-pillar="' + p.id + '"><circle cx="' + q.x + '" cy="' + q.y + '" r="' + r + '" fill="var(--panel)" stroke="var(--accent)" stroke-width="2"/>' +
      '<circle cx="' + q.x + '" cy="' + q.y + '" r="' + (r-5) + '" fill="none" stroke="var(--ok)" stroke-width="4" stroke-dasharray="' + (m*2*Math.PI*(r-5)) + ' 999" transform="rotate(-90 ' + q.x + ' ' + q.y + ')"/>' +
      '<text x="' + q.x + '" y="' + (q.y+4) + '" text-anchor="middle" style="font-weight:700">' + p.id + '</text>' +
      '<text x="' + q.x + '" y="' + (q.y+r+14) + '" text-anchor="middle">' + esc(p.title.length > 30 ? p.title.slice(0,28) + "..." : p.title) + '</text>' +
      '<title>' + esc(p.title) + ' (' + p.talks.length + ' talks)</title></g>';
  });
  svg += "</svg>";
  var html = "<h1>Concept map</h1><p class='small'>Arrows point from a prerequisite pillar to the pillar that builds on it. Ring fill is recall mastery. Click a pillar to open its chapter.</p><div id='mapwrap'>" + svg + "</div>";
  html += "<h2>Talks by pillar</h2>";
  idx.pillars.forEach(function(p){
    html += "<h3>" + p.id + " " + esc(p.title) + "</h3><ul>";
    p.talks.forEach(function(tid){ var t = idx.talks.filter(function(x){return x.talk_id === tid;})[0]; if(t){ html += '<li><a href="#/' + esc(t.path) + '" data-doc="' + esc(t.path) + '">' + esc(t.title) + "</a></li>"; } });
    html += "</ul>";
  });
  $("#doc").innerHTML = html;
  $("#doc").querySelectorAll("g[data-pillar]").forEach(function(g){ g.addEventListener("click", function(){ var p = idx.pillars.filter(function(x){return x.id === g.getAttribute("data-pillar");})[0]; if(p && p.chapter){ openDoc(p.chapter); } }); });
  S.scope = "all"; renderNav(); document.body.classList.remove("nav-open"); window.scrollTo(0, 0);
}
/* ---------- navigation ---------- */
function option(v, label, cur){ return '<option value="' + esc(v) + '"' + (cur === v ? " selected" : "") + ">" + esc(label) + "</option>"; }
function renderNav(){
  var idx = S.index; if(!idx){ return; }
  var f = S.filters, h = "";
  h += '<h4>Start</h4><a class="item" href="#/map" data-map="1">Interactive concept map</a>';
  idx.docs.forEach(function(d){ h += '<a class="item' + (S.path === d.path ? " active" : "") + '" href="#/' + esc(d.path) + '" data-doc="' + esc(d.path) + '">' + esc(d.title) + "</a>"; });
  h += "<h4>Pillar chapters</h4>";
  idx.pillars.forEach(function(p){
    var m = (p.mastery && p.mastery.mastery) || 0;
    var inner = '<div>' + p.id + " " + esc(p.title) + '</div><div class="bar"><i style="width:' + Math.round(m*100) + '%"></i></div><div class="meta">' + p.talks.length + " talks, " + Math.round(m*100) + "% mastery</div>";
    h += p.chapter ? '<a class="item' + (S.path === p.chapter ? " active" : "") + '" href="#/' + esc(p.chapter) + '" data-doc="' + esc(p.chapter) + '">' + inner + "</a>" : '<div class="item" style="opacity:.6">' + inner + "</div>";
  });
  var schemas = {}, regimes = {}, visuals = {};
  idx.talks.forEach(function(t){ schemas[t.schema] = 1; regimes[t.regime] = 1; visuals[t.visual] = 1; });
  h += "<h4>Tier 1 talk cards (" + idx.talks.length + ")</h4><div class='filters'>" +
    '<select data-f="pillar"><option value="">All pillars</option>' + idx.pillars.map(function(p){ return option(p.id, p.id + " " + p.title, f.pillar); }).join("") + "</select>" +
    '<select data-f="schema"><option value="">All schemas</option>' + Object.keys(schemas).sort().map(function(v){ return option(v, "Schema " + v, f.schema); }).join("") + "</select>" +
    '<select data-f="regime"><option value="">All regimes</option>' + Object.keys(regimes).sort().map(function(v){ return option(v, v, f.regime); }).join("") + "</select>" +
    '<select data-f="visual"><option value="">Any visual flag</option>' + Object.keys(visuals).sort().map(function(v){ return option(v, "Visual " + v, f.visual); }).join("") + "</select></div>";
  idx.talks.filter(function(t){
    return (!f.pillar || t.pillars.indexOf(f.pillar) >= 0) && (!f.schema || t.schema === f.schema) && (!f.regime || t.regime === f.regime) && (!f.visual || t.visual === f.visual);
  }).forEach(function(t){
    h += '<a class="item' + (S.path === t.path ? " active" : "") + '" href="#/' + esc(t.path) + '" data-doc="' + esc(t.path) + '"><div>' + esc(t.title) + '</div><div class="meta">' + esc(t.speaker) + " | " + esc(t.duration) + " | " + esc(t.schema) + " | " + esc(t.regime) + " | vis " + esc(t.visual) + "</div></a>";
  });
  if(STATIC){ h += "<h4>Your progress (this browser)</h4><button data-act='export'>Export</button> <label class='small'>Import <input type='file' accept='application/json' data-act='import' style='display:none'></label><div class='meta'>Progress lives in this browser only. Export to move it to another device.</div>"; }
  $("#navbody").innerHTML = h;
  $("#navbody").querySelectorAll("[data-act=export]").forEach(function(b){ b.addEventListener("click", function(){
    var blob = new Blob([JSON.stringify(loadState())], {type: "application/json"}), a = document.createElement("a");
    a.href = URL.createObjectURL(blob); a.download = "kb-progress.json"; a.click(); }); });
  $("#navbody").querySelectorAll("input[data-act=import]").forEach(function(inp){ inp.addEventListener("change", function(){
    var f = inp.files[0]; if(!f){ return; }
    f.text().then(function(t){ saveState(JSON.parse(t)); return api("/api/index"); }).then(function(idx){ S.index = idx; renderNav(); }).catch(function(e){ alert("Import failed: " + e.message); }); }); });
  $("#navbody").querySelectorAll("select[data-f]").forEach(function(sel){ sel.addEventListener("change", function(){ S.filters[sel.getAttribute("data-f")] = sel.value; renderNav(); }); });
}
$("#nav").addEventListener("click", function(e){
  var a = e.target.closest("a"); if(!a){ return; }
  if(a.getAttribute("data-map")){ e.preventDefault(); openMap(); return; }
  var d = a.getAttribute("data-doc"); if(d){ e.preventDefault(); openDoc(d); document.body.classList.remove("nav-open"); }
});
$("#doc").addEventListener("click", function(e){
  var a = e.target.closest("a[data-doc]"); if(a){ e.preventDefault(); openDoc(a.getAttribute("data-doc")); }
});
var searchTimer = null;
$("#search").addEventListener("input", function(){
  clearTimeout(searchTimer);
  var q = this.value.trim();
  searchTimer = setTimeout(function(){
    if(!q){ $("#results").innerHTML = ""; return; }
    api("/api/search?q=" + encodeURIComponent(q)).then(function(r){
      $("#results").innerHTML = "<h4 style='margin:10px 0 4px;font-size:.78rem;color:var(--muted)'>RESULTS</h4>" + (r.results.length ? r.results.map(function(x){
        return '<a class="item" href="#/' + esc(x.path) + '" data-doc="' + esc(x.path) + '"><div>' + esc(x.title) + '</div><div class="meta">' + esc(x.snippet) + "</div></a>"; }).join("") : "<div class='meta'>No matches.</div>");
    }).catch(function(e){ $("#results").innerHTML = "<div class='meta'>" + esc(e.message) + "</div>"; });
  }, 250);
});
/* ---------- active recall drawer ---------- */
function loadRecall(){
  var d = $("#drawer");
  d.innerHTML = '<p class="small">Loading questions...</p>';
  api("/api/recall?scope=" + encodeURIComponent(S.scope)).then(function(r){
    var scopeLabel = S.scope === "all" ? "Due today (all)" : S.scope.indexOf("talk:") === 0 ? "This talk" : "This pillar";
    var pm = S.scope.indexOf("pillar:") === 0 ? S.index.pillars.filter(function(p){ return p.id === S.scope.slice(7); })[0] : null;
    var h = "<button class='close-drawer'>Close</button><h3 style='margin-top:0'>Active recall: " + scopeLabel + "</h3>";
    if(pm && pm.mastery){ h += '<div class="small">Pillar mastery ' + Math.round((pm.mastery.mastery||0)*100) + '%</div><div class="bar" style="height:8px"><i style="width:' + Math.round((pm.mastery.mastery||0)*100) + '%"></i></div>'; }
    if(!r.cards.length){ h += "<p class='small'>No questions for this view yet.</p>"; }
    r.cards.forEach(function(c){
      h += '<div class="q" data-q="' + esc(c.q_id) + '"><span class="badge">' + esc(c.source === "pillar" ? "drill" : c.type) + '</span><span class="badge">' + esc(c.difficulty) + '</span><span class="badge">' + (c.idx < 0 ? "new" : c.is_due ? "due" : "due " + esc(c.due)) + '</span>' +
        '<div style="margin-top:6px">' + esc(c.prompt) + '</div><textarea placeholder="Type your answer first. The rubric unlocks after you answer."></textarea>' +
        '<button class="primary reveal" disabled>Reveal rubric</button><div class="rubric-slot"></div></div>';
    });
    d.innerHTML = h;
    d.querySelector(".close-drawer").addEventListener("click", function(){ setDrawer(false); });
    d.querySelectorAll(".q").forEach(wireQuestion);
  }).catch(function(e){ d.innerHTML = "<p>" + esc(e.message) + "</p>"; });
}
function wireQuestion(box){
  var ta = box.querySelector("textarea"), btn = box.querySelector(".reveal"), slot = box.querySelector(".rubric-slot"), qid = box.getAttribute("data-q");
  ta.addEventListener("input", function(){ btn.disabled = ta.value.trim().length < 5; });
  btn.addEventListener("click", function(){
    btn.disabled = true;
    api("/api/answer", {q_id: qid, answer: ta.value}).then(function(r){
      ta.disabled = true; btn.style.display = "none";
      var h = '<div class="rubric"><strong>Key points</strong><ul>' + r.key_points.map(function(x){ return "<li>" + esc(x) + "</li>"; }).join("") + "</ul><strong>Common traps</strong><ul>" + r.common_traps.map(function(x){ return "<li>" + esc(x) + "</li>"; }).join("") + "</ul>";
      var srcs = (r.timestamps || []).map(function(t){ return t.href ? '<a class="ts" target="_blank" rel="noopener" href="' + esc(t.href) + '">' + esc(t.label) + "</a>" : '<span class="ts">' + esc(t.label) + "</span>"; }).join(" ");
      if(srcs || r.sources){ h += '<div class="small">Sources: ' + srcs + " " + esc(r.sources || "") + "</div>"; }
      h += '<div class="grades"><button data-g="again">Again</button><button data-g="hard">Hard</button><button data-g="good">Good</button><button data-g="easy">Easy</button></div></div>';
      slot.innerHTML = h;
      slot.querySelectorAll("[data-g]").forEach(function(b){ b.addEventListener("click", function(){
        slot.querySelectorAll("[data-g]").forEach(function(x){ x.disabled = true; });
        api("/api/grade", {q_id: qid, grade: b.getAttribute("data-g")}).then(function(g){
          box.classList.add("done");
          slot.insertAdjacentHTML("beforeend", '<div class="small">Saved. Next review in ' + g.interval_days + " day(s) (" + esc(g.due) + ").</div>");
          api("/api/index").then(function(idx){ S.index = idx; renderNav(); });
        }).catch(function(e){ slot.insertAdjacentHTML("beforeend", '<div class="small" style="color:var(--bad)">' + esc(e.message) + "</div>"); });
      }); });
    }).catch(function(e){ btn.disabled = false; slot.innerHTML = '<div class="small" style="color:var(--bad)">' + esc(e.message) + "</div>"; });
  });
}
function setDrawer(open){
  var app = $("#app"); app.classList.toggle("drawer-open", open);
  $("#recalltoggle").classList.toggle("on", open);
  if(open){ document.body.classList.remove("nav-open"); loadRecall(); }
}
$("#recalltoggle").addEventListener("click", function(){ setDrawer(!$("#app").classList.contains("drawer-open")); });
$("#recall2").addEventListener("click", function(){ setDrawer(!$("#app").classList.contains("drawer-open")); });
$("#menu").addEventListener("click", function(){ $("#app").classList.remove("drawer-open"); document.body.classList.toggle("nav-open"); });
$("#predict").addEventListener("click", function(){
  S.predict = !S.predict; this.classList.toggle("on", S.predict);
  document.body.classList.toggle("predict", S.predict);
  if(S.path && S.path.indexOf("01_talks") >= 0){ openDoc(S.path); }
});
$("#theme").addEventListener("click", function(){
  var cur = document.documentElement.getAttribute("data-theme");
  var next = cur === "dark" ? "light" : "dark";
  document.documentElement.setAttribute("data-theme", next);
  try { localStorage.setItem("kb-theme", next); } catch(e) {}
  runMermaid();
});
try { var saved = localStorage.getItem("kb-theme"); if(saved){ document.documentElement.setAttribute("data-theme", saved); } } catch(e) {}
function route(){
  var h = decodeURIComponent(location.hash.replace(/^#\/?/, ""));
  if(h === "map"){ openMap(); }
  else if(h){ openDoc(h); }
  else if(S.index.docs.length){ openDoc(S.index.docs[0].path); }
  else if(S.index.pillars.length && S.index.pillars[0].chapter){ openDoc(S.index.pillars[0].chapter); }
  else if(S.index.talks.length){ openDoc(S.index.talks[0].path); }
  else { $("#doc").innerHTML = "<p>No content yet.</p>"; }
}
window.addEventListener("popstate", route);
api("/api/index").then(function(idx){
  S.index = idx; renderNav(); route();
  var s = document.createElement("script");
  s.src = "https://cdn.jsdelivr.net/npm/mermaid@11.4.0/dist/mermaid.min.js"; s.async = true;
  s.onload = function(){ runMermaid(); };
  document.head.appendChild(s);
}).catch(function(e){ $("#doc").innerHTML = "<p>Failed to load index: " + esc(e.message) + "</p>"; });
</script>
</body>
</html>
"""


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--port", type=int, default=8765)
    parser.add_argument("--host", default="127.0.0.1", help="use 0.0.0.0 to open it from a phone on the same wifi (no auth)")
    parser.add_argument("--build-static", metavar="DIR", help="write a GitHub Pages site to DIR and exit")
    args = parser.parse_args()
    if args.build_static:
        build_static(Path(args.build_static))
        return 0
    server = ThreadingHTTPServer((args.host, args.port), Handler)
    print(f"Serving on http://localhost:{args.port}  (Ctrl-C to stop)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
