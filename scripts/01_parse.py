#!/usr/bin/env python3.12
"""Stage 0: parse raw_videos.txt, dedupe, score, tier, flag the adversarial pilot."""
import json
import re
import sys
import difflib
from collections import Counter, defaultdict
from typing import Any, Dict, List, Optional, Tuple

from common import (DATA, RAW_VIDEOS, atomic_write, connect, fmt_hms, norm_key, now_utc,
                    parse_duration, sha1_hex, slugify)

PIPE_RE = re.compile(r"^(\d{1,3}(?::\d{2}){1,2})\s+\|\s+(.+)\s+\|\s+([^|]+)$")
DUR_ONLY_RE = re.compile(r"^\d{1,3}(?::\d{2}){1,2}$")
META_RE = re.compile(r"(\bviews?\b|\bago$)")
URL_RE = re.compile(r"https?://\S+")
VID_RE = re.compile(r"(?:v=|youtu\.be/|/shorts/|/embed/)([A-Za-z0-9_-]{11})")

CHANNEL_AUTHORITY = [
    ("strange loop", 1.0), ("computer history museum", 1.0), ("clojuretv", 1.0), ("cppcon", 1.0),
    ("stanford", 0.95), ("mit opencourseware", 0.95), ("mitcbmm", 0.9), ("uc berkeley", 0.9),
    ("goto conferences", 0.9), ("talks at google", 0.85), ("google techtalks", 0.85),
    ("molly rocket", 0.9), ("curry on", 0.85), ("papers we love", 0.85), ("papersWeLove".lower(), 0.85),
    ("usenix", 0.9), ("media.ccc.de", 0.85), ("28c3", 0.85), ("code sync", 0.8),
    ("the linux foundation", 0.8), ("infoq", 0.75), ("pycon", 0.8), ("elm-conf", 0.8),
    ("elm europe", 0.8), ("elixirconf", 0.8), ("confreaks", 0.75), ("defconconference", 0.8),
    ("black hat", 0.8), ("ndc conferences", 0.75), ("jsconf", 0.7), ("o'reilly", 0.65),
    ("gdc", 0.8), ("the julia programming language", 0.75), ("zig showtime", 0.7),
    ("linux.conf.au", 0.75), ("fosdem", 0.75), ("redmonk", 0.7), ("erlang solutions", 0.75),
    ("european lisp symposium", 0.85), ("association for computing machinery", 0.85),
    ("microsoft research", 0.85), ("the go programming language", 0.8), ("rust programming language", 0.8),
    ("google", 0.6), ("y combinator", 0.7), ("startupschool", 0.6), ("ted", 0.6),
    ("computer chronicles", 0.8), ("the perl and raku", 0.7), ("dyalog", 0.65),
]

SPEAKERS = [
    "alan kay", "rich hickey", "bret victor", "bryan cantrill", "guy steele", "joe armstrong",
    "simon peyton jones", "hamming", "knuth", "dijkstra", "moxie marlinspike", "sussman",
    "mickens", "kleppmann", "hillel wayne", "stonebraker", "smil", "jancovici", "ted nelson",
    "norvig", "evan czaplicki", "beazley", "will wilson", "richard cook", "gary bernhardt",
    "stuart halloway", "wlaschin", "chris lattner", "jim keller", "herb sutter",
    "chandler carruth", "andrew kelley", "cliff click", "rob pike", "ryan dahl", "paul graham",
    "tony hoare", "richard hipp", "mckusick", "brian goetz", "ivan sutherland", "michael levin",
    "joscha bach", "crockford", "felienne", "conal elliott", "geoffrey west", "moglen",
    "lessig", "doctorow", "christopher domas", "minnich", "bunnie", "dan geer", "stewart brand",
    "timothy snyder", "voevodsky", "karpathy", "gowers", "alexis king", "sandy pentland",
    "jim weirich", "yaron minsky", "peter alvaro", "matt godbolt", "dan ingalls", "dave ackley",
    "chuck moore", "gerald sussman", "ward cunningham", "richard feldman", "tom stuart",
]

TOPIC_WORDS = ["principle", "theory", "fundamental", "simple", "simplicity", "complex", "design",
               "abstraction", "consistency", "proof", "model", "architecture", "systems", "history",
               "future", "essence", "hard parts", "mechanism", "philosophy", "optimization",
               "invariant", "failure", "first principles", "why", "foundations"]

DOMAIN_RULES = [
    ("security_privacy", ["security", "crypto", "privacy", "hack", "exploit", "defcon", "def con",
                          "black hat", "blackhat", "ssl", "vulnerab", "malware", "stuxnet", "surveillance",
                          "bitcoin", "blockchain", "lock", "opsec", "phishing", "libressl", "bluehat",
                          "reverse engineering", "mov", "backdoor", "nsa", "kgb", "whistleblow"]),
    ("hci_future_computing", ["alan kay", "bret victor", "xanadu", "ted nelson", "sketchpad",
                              "intertwingled", "future of programming", "notebook", "live cod", "papert",
                              "humane", "dynamicland", "cedar", "alto system", "symbolics", "lisp machine",
                              "how to invent the future", "inventing on principle", "engelbart"]),
    ("distributed_data", ["distributed", "consistency", "crdt", "raft", "consensus", "database", "sql",
                          "postgres", "kafka", "scal", "replication", "eventual", "lucene", "redis", "dtrace",
                          "stonebraker", "big data", "queries", "query", "zfs", "file system", "storage",
                          "networking", "tcp", "capacity", "rate limit", "duckdb", "sqlite"]),
    ("languages_types", ["language", "lisp", "clojure", "haskell", "type", "functional", "compiler",
                         "parsing", "parser", "rust", "zig", "elm", "julia", "smalltalk", "apl", "prolog",
                         "racket", "scala", "ocaml", "idris", "lambda", "monad", "elixir", "erlang", "ruby",
                         "python", "javascript", "typescript", "react", "c++", "golang", "go ", "perl", "raku",
                         "swift", "jai", "wasm", "webassembly", "emacs", "tree-sitter", "lenses", "dart",
                         "concatenative", "miniKanren".lower(), "shen", "factor", "d language", "dconf", "ats",
                         "exceptions", "undefined behavior", "programming"]),
    ("systems_hardware", ["operating system", "kernel", "linux", "bsd", "unix", "cpu", "fpga", "hardware",
                          "risc", "chip", "memory", "allocator", "cache", "latency", "performance",
                          "container", "jvm", "gpu", "firmware", "x86", "wayland", "systemd", "solaris",
                          "jails", "arm", "pcb", "eda", "debugger", "minix", "moore", "silicon", "bios",
                          "boot", "async", "threads", "concurrency", "gil"]),
    ("graphics_games_media", ["game", "gdc", "shader", "graphics", "render", "demo", "sonic pi", "music",
                              "procedural", "audio", "synth", "sequencer", "diablo", "doom", "halide",
                              "signed distance", "webgl", "amiga", "c64", "bbc micro", "dx7", "comedy"]),
    ("science_math", ["math", "physics", "statistic", "bayesian", "category theory", "geometric",
                      "entropy", "complexity", "neural", "deep learning", "machine learning", " ai ",
                      "biolog", "bioelectric", "determinant", "monte carlo", "differentiation", "knuth",
                      "hamming", "conjecture", "quantum", "photon", "optics", "light waves", "photosynth",
                      "dual photography", "interference", "nlp", "attention", "attia", "sleep",
                      "genetic", "cell", "sun into", "telescope", "voyager"]),
    ("energy_climate_policy", ["energy", "climate", "nuclear", "smil", "jancovici", "urban", "transport",
                               "cycling", "voting", "election", "copyright", "policy", "geopolit",
                               "economics", "law", "tax", "healthcare", "government", "permaculture",
                               "housing", "suburban", "strong towns", "land value", "patent", "telecom",
                               "monopoly", "senate", "friedman", "epic v apple", "steam heating",
                               "dense urban", "orbital", "eu has orbits", "japan"]),
    ("culture_history", ["history", "documentary", "interview", "oral history", "bbs", "museum",
                         "biography", "tribute", "conversation", "kedi", "stewart brand", "legend"]),
    ("software_practice", ["agile", "testing", "rails", "architecture", "design", "open source",
                           "leadership", "engineering", "debugging", "devs", "process", "documentation",
                           "maintain", "production", "startup", "founder", "code", "software", "api",
                           "web", "browser", "notebooks", "excel", "tdd", "refactor", "depression"]),
]


def classify_domain(title: str, channel: str) -> str:
    hay = f" {norm_key(title)} {norm_key(channel)} "
    raw = f" {title.lower()} {channel.lower()} "
    for domain, words in DOMAIN_RULES:
        for word in words:
            if word in raw or f" {word} " in hay:
                return domain
    return "other"


def channel_authority(channel: str) -> float:
    low = channel.lower()
    best = 0.45
    for needle, weight in CHANNEL_AUTHORITY:
        if needle in low:
            best = max(best, weight)
    return best


def duration_signal(sec: int) -> float:
    minutes = sec / 60.0
    if minutes < 3:
        return 0.2
    if minutes < 10:
        return 0.4
    if minutes < 20:
        return 0.65
    if minutes < 35:
        return 0.9
    if minutes < 65:
        return 1.0
    if minutes < 100:
        return 0.85
    if minutes < 180:
        return 0.7
    return 0.5


def speaker_signal(title: str, channel: str) -> float:
    hay = f"{title} {channel}".lower()
    return 1.0 if any(name in hay for name in SPEAKERS) else 0.0


def topic_signal(title: str) -> float:
    low = title.lower()
    hits = sum(1 for word in TOPIC_WORDS if word in low)
    return min(1.0, hits / 2.0)


def priority_score(title: str, channel: str, sec: int) -> float:
    score = (0.35 * channel_authority(channel) + 0.30 * speaker_signal(title, channel)
             + 0.20 * duration_signal(sec) + 0.15 * topic_signal(title))
    return round(score, 4)


def parse_lines(lines: List[str]) -> Tuple[List[Dict[str, Any]], List[Tuple[int, str]], int]:
    entries: List[Dict[str, Any]] = []
    quarantined: List[Tuple[int, str]] = []
    header_lines = 0
    i = 0
    total = len(lines)
    while i < total:
        raw = lines[i].rstrip("\n")
        text = raw.strip()
        line_no = i + 1
        if not text:
            i += 1
            continue
        inline_url = None
        match_url = URL_RE.search(text)
        probe = text
        if match_url:
            inline_url = match_url.group(0)
            probe = (text[:match_url.start()] + text[match_url.end():]).strip(" |")
        piped = PIPE_RE.match(probe)
        if piped:
            dur = parse_duration(piped.group(1))
            if dur is None:
                quarantined.append((line_no, raw))
            else:
                entries.append({"duration_str": piped.group(1), "duration_sec": dur,
                                "title": piped.group(2).strip(), "channel": piped.group(3).strip(),
                                "line_start": line_no, "line_end": line_no, "url": inline_url})
            i += 1
            continue
        if DUR_ONLY_RE.match(probe) and i + 2 < total and parse_duration(probe) is not None:
            title = lines[i + 1].strip()
            channel = lines[i + 2].strip()
            end = i + 2
            if i + 3 < total and META_RE.search(lines[i + 3].strip()):
                end = i + 3
            if title and channel and not DUR_ONLY_RE.match(title):
                entries.append({"duration_str": probe, "duration_sec": parse_duration(probe),
                                "title": title, "channel": channel,
                                "line_start": line_no, "line_end": end + 1, "url": inline_url})
                i = end + 1
                continue
        if not entries:
            header_lines += 1
        else:
            quarantined.append((line_no, raw))
        i += 1
    return entries, quarantined, header_lines


ROMAN_TOKENS = {"i", "ii", "iii", "iv", "v", "vi", "vii", "viii", "ix", "x"}


def digit_tokens(text: str) -> List[str]:
    return sorted(re.findall(r"\d+", text))


class UnionFind:
    def __init__(self, n: int) -> None:
        self.parent = list(range(n))

    def find(self, x: int) -> int:
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def union(self, a: int, b: int) -> None:
        ra, rb = self.find(a), self.find(b)
        if ra != rb:
            self.parent[max(ra, rb)] = min(ra, rb)


def group_duplicates(entries: List[Dict[str, Any]]) -> Dict[int, List[int]]:
    keys = [norm_key(e["title"]) for e in entries]
    uf = UnionFind(len(entries))
    for a in range(len(entries)):
        for b in range(a + 1, len(entries)):
            da, db = entries[a]["duration_sec"], entries[b]["duration_sec"]
            if abs(da - db) > 0.08 * max(da, db):
                continue
            if digit_tokens(keys[a]) != digit_tokens(keys[b]):
                continue
            if (set(keys[a].split()) ^ set(keys[b].split())) & ROMAN_TOKENS:
                continue
            if keys[a] == keys[b] or difflib.SequenceMatcher(None, keys[a], keys[b]).ratio() >= 0.88:
                uf.union(a, b)
    groups: Dict[int, List[int]] = defaultdict(list)
    for idx in range(len(entries)):
        groups[uf.find(idx)].append(idx)
    return groups


def select_tier(pool: List[Dict[str, Any]], count: int) -> List[Dict[str, Any]]:
    chosen: List[Dict[str, Any]] = []
    domain_counts: Counter = Counter()
    channel_counts: Counter = Counter()
    remaining = list(pool)
    while remaining and len(chosen) < count:
        best = max(remaining, key=lambda t: (t["score"] - 0.03 * domain_counts[t["domain"]]
                                             - 0.02 * channel_counts[t["channel_key"]], -t["first_line"]))
        chosen.append(best)
        remaining.remove(best)
        domain_counts[best["domain"]] += 1
        channel_counts[best["channel_key"]] += 1
    return chosen


NON_LATIN_RE = re.compile(r"[Ѐ-ӿ぀-ヿ一-鿿가-힯؀-ۿ]")


def pick_pilot(talks: List[Dict[str, Any]], overrides: Dict[str, str]) -> Dict[int, str]:
    """Return {index in talks: role}. Deterministic: best priority score per role, no reuse."""
    used: Dict[int, str] = {}
    by_score = sorted(range(len(talks)), key=lambda i: (-talks[i]["score"], talks[i]["first_line"]))

    def title_of(i: int) -> str:
        return talks[i]["title"].lower()

    def pick(role: str, predicate) -> None:
        wanted = overrides.get(role)
        if wanted:
            for i in by_score:
                if i not in used and wanted.lower() in title_of(i):
                    used[i] = role
                    return
        for i in by_score:
            if i not in used and predicate(talks[i]):
                used[i] = role
                return

    def has(t: Dict[str, Any], words: List[str]) -> bool:
        hay = (t["title"] + " " + t["channel"]).lower()
        return any(w in hay for w in words)

    pick("10 captionless/hard-to-fetch", lambda t: has(t, ["razor1911", "bad apple 64", "flying dream"]))
    pick("09 auto-captioned", lambda t: has(t, ["defcon 18 changing threats", "movfuscator", "lotus improv"]))
    pick("08 non-English/mixed title", lambda t: bool(NON_LATIN_RE.search(t["title"]))
         or has(t, ["pünktlichkeit", "english translation"]))
    pick("03 2+ hr lecture/oral history", lambda t: t["duration_sec"] >= 7200
         and has(t, ["oral history", "lecture", "interview", "documentary", "seminar", "conversation", "tutorial", "live stream"]))
    pick("04 visual/live demo", lambda t: t["duration_sec"] <= 3600 and has(t, ["bret victor", "demo", "live-cod", "live cod", "sketchpad",
                                                    "symbolics", "cedar", "xanadu", "live stream", "livestream"]))
    pick("05 math/type theory", lambda t: has(t, ["type theory", "category theory", "lambda calculus", "geometric algebra",
                                                    "determinant", "foundations of mathematics", "monte carlo",
                                                    "differentiation", "conjecture", "halting problem", "idris",
                                                    "type system", "lenses, folds", "succinct"]))
    pick("06 distributed systems", lambda t: has(t, ["distributed", "crdt", "consensus", "raft", "eventual consistency"]))
    pick("07 satirical/contrarian", lambda t: has(t, ["mickens", "considered harmful", "bad idea", "you suck at",
                                                        "yell at cloud"]))
    pick("01 short 3-10m", lambda t: 180 <= t["duration_sec"] <= 600)
    pick("02 standard 30-60m mechanism", lambda t: 1800 <= t["duration_sec"] <= 3600
         and has(t, ["how ", "architecture", "design", "scaling", "internals", "compiler", "performance", "allocator"]))
    return used


def main() -> int:
    lines = RAW_VIDEOS.read_text(encoding="utf-8").splitlines()
    entries, quarantined, header_lines = parse_lines(lines)
    atomic_write(DATA / "quarantined_parse.txt",
                 "".join(f"{n}\t{t}\n" for n, t in quarantined))

    for idx, entry in enumerate(entries):
        entry["rec_id"] = sha1_hex(f"{norm_key(entry['title'])}|{norm_key(entry['channel'])}|{entry['duration_sec']}|{idx}")
    # A repeated identical line keeps its own recording id through the position index.
    groups = group_duplicates(entries)

    talks: List[Dict[str, Any]] = []
    used_ids = set()
    for members in groups.values():
        members.sort()
        keys = [norm_key(entries[m]["title"]) for m in members]
        base_key = min(keys)
        talk_id = sha1_hex(base_key)
        salt = 2
        while talk_id in used_ids:
            talk_id = sha1_hex(f"{base_key}#{salt}")
            salt += 1
        used_ids.add(talk_id)
        canonical = max(members, key=lambda m: (channel_authority(entries[m]["channel"]), -m))
        ent = entries[canonical]
        talks.append({
            "talk_id": talk_id, "members": members, "canonical": canonical, "title": ent["title"],
            "channel": ent["channel"], "channel_key": norm_key(ent["channel"]),
            "duration_sec": ent["duration_sec"], "duration_str": ent["duration_str"],
            "first_line": min(entries[m]["line_start"] for m in members),
            "domain": classify_domain(ent["title"], ent["channel"]),
            "score": priority_score(ent["title"], ent["channel"], ent["duration_sec"]),
            "duplicate_group": ("dg_" + sha1_hex("|".join(entries[m]["rec_id"] for m in members), 8))
            if len(members) > 1 else None,
        })
    talks.sort(key=lambda t: t["first_line"])

    tier1 = select_tier(talks, 45)
    remaining = [t for t in talks if t not in tier1]
    tier2 = select_tier(remaining, 120)
    tier1_ids = {t["talk_id"] for t in tier1}
    tier2_ids = {t["talk_id"] for t in tier2}
    for talk in talks:
        talk["tier"] = 1 if talk["talk_id"] in tier1_ids else 2 if talk["talk_id"] in tier2_ids else 3

    overrides_path = DATA / "pilot_overrides.json"
    overrides = json.loads(overrides_path.read_text()) if overrides_path.exists() else {}
    pilot = pick_pilot(talks, overrides)

    conn = connect()
    stamp = now_utc()
    with conn:
        conn.execute("DELETE FROM quarantine")
        conn.executemany("INSERT INTO quarantine VALUES (?,?)", quarantined)
        for idx, talk in enumerate(talks):
            slug = slugify(talk["title"])
            conn.execute(
                """INSERT INTO talks(talk_id,title,channel,duration_sec,duration_str,source_line_start,
                   source_line_end,domain,priority_score,tier,pilot,pilot_role,duplicate_group,
                   primary_rec_id,slug,parsed_at) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
                   ON CONFLICT(talk_id) DO UPDATE SET title=excluded.title, channel=excluded.channel,
                   duration_sec=excluded.duration_sec, duration_str=excluded.duration_str,
                   source_line_start=excluded.source_line_start, source_line_end=excluded.source_line_end,
                   domain=excluded.domain, priority_score=excluded.priority_score, tier=excluded.tier,
                   pilot=excluded.pilot, pilot_role=excluded.pilot_role,
                   duplicate_group=excluded.duplicate_group, primary_rec_id=excluded.primary_rec_id,
                   slug=excluded.slug, parsed_at=excluded.parsed_at""",
                (talk["talk_id"], talk["title"], talk["channel"], talk["duration_sec"], talk["duration_str"],
                 min(entries[m]["line_start"] for m in talk["members"]),
                 max(entries[m]["line_end"] for m in talk["members"]),
                 talk["domain"], talk["score"], talk["tier"], 1 if idx_in(talks, talk, pilot) else 0,
                 pilot_role_of(talks, talk, pilot), talk["duplicate_group"],
                 entries[talk["canonical"]]["rec_id"], slug, stamp))
            for m in talk["members"]:
                ent = entries[m]
                vid = None
                if ent["url"]:
                    found = VID_RE.search(ent["url"])
                    vid = found.group(1) if found else None
                conn.execute(
                    """INSERT INTO recordings(rec_id,talk_id,title,channel,duration_sec,duration_str,
                       source_line_start,source_line_end,inline_url,is_primary,video_id,url,identity_status)
                       VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)
                       ON CONFLICT(rec_id) DO UPDATE SET talk_id=excluded.talk_id, is_primary=excluded.is_primary,
                       source_line_start=excluded.source_line_start, source_line_end=excluded.source_line_end""",
                    (ent["rec_id"], talk["talk_id"], ent["title"], ent["channel"], ent["duration_sec"],
                     ent["duration_str"], ent["line_start"], ent["line_end"], ent["url"],
                     1 if m == talk["canonical"] else 0, vid,
                     f"https://www.youtube.com/watch?v={vid}" if vid else None,
                     "verified" if vid else "unresolved"))
        live_talks = [t["talk_id"] for t in talks]
        live_recs = [entries[m]["rec_id"] for t in talks for m in t["members"]]
        conn.execute(f"DELETE FROM recordings WHERE fetch_status='pending' AND rec_id NOT IN ({','.join('?'*len(live_recs))})", live_recs)
        conn.execute(f"DELETE FROM talks WHERE talk_id NOT IN ({','.join('?'*len(live_talks))}) AND talk_id NOT IN (SELECT talk_id FROM recordings)", live_talks)
    dup_groups = [t for t in talks if t["duplicate_group"]]
    tier_counts = Counter(t["tier"] for t in talks)
    print(f"raw lines: {len(lines)}  header lines skipped: {header_lines}")
    print(f"recordings parsed: {len(entries)}  distinct talks: {len(talks)}  quarantined lines: {len(quarantined)}")
    print(f"duplicate groups: {len(dup_groups)} (covering {sum(len(t['members']) for t in dup_groups)} recordings)")
    for t in dup_groups:
        print(f"  {t['duplicate_group']}: " + " || ".join(
            f"L{entries[m]['line_start']} {entries[m]['channel']} {entries[m]['duration_str']}" for m in t["members"])
            + f"  <- {t['title'][:60]}")
    print(f"tiers: T1={tier_counts[1]} T2={tier_counts[2]} T3={tier_counts[3]}")
    print("domains in Tier 1: " + ", ".join(f"{d}={c}" for d, c in Counter(t['domain'] for t in tier1).most_common()))
    print("\nPILOT (10 adversarial talks):")
    for i, role in sorted(pilot.items(), key=lambda kv: kv[1]):
        t = talks[i]
        print(f"  [{role}] {t['talk_id']} T{t['tier']} {t['duration_str']:>8} {t['channel'][:28]:28} | {t['title'][:70]}")
    missing = 10 - len(pilot)
    if missing:
        print(f"WARNING: {missing} pilot role(s) unfilled")
    return 0


def idx_in(talks: List[Dict[str, Any]], talk: Dict[str, Any], pilot: Dict[int, str]) -> bool:
    return any(talks[i] is talk for i in pilot)


def pilot_role_of(talks: List[Dict[str, Any]], talk: Dict[str, Any], pilot: Dict[int, str]) -> Optional[str]:
    for i, role in pilot.items():
        if talks[i] is talk:
            return role
    return None


if __name__ == "__main__":
    sys.exit(main())
