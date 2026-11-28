#!/usr/bin/env python3.12
"""Active-recall CLI for the HackerTube knowledge base. Standard library only.

  python3.12 study.py review [--pillar NN] [--limit N] [--new N]
  python3.12 study.py drill [pillar]
  python3.12 study.py stats

Cards come from kb/retrieval/questions.jsonl + rubrics.jsonl (talk questions) and from the
pillar chapters + kb/retrieval/pillar_keys (pillar drills). State lives in data/mastery.db.
"""
import argparse
import datetime
import json
import re
import sqlite3
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

ROOT = Path(__file__).resolve().parent
KB = ROOT / "kb"
DATA = ROOT / "data"
MASTERY_DB = DATA / "mastery.db"
INTERVALS = [1, 3, 7, 21, 60]
GRADES = {"1": "again", "2": "hard", "3": "good", "4": "easy", "a": "again", "h": "hard", "g": "good", "e": "easy"}


def connect_mastery() -> sqlite3.Connection:
    DATA.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(MASTERY_DB, timeout=30)
    conn.row_factory = sqlite3.Row
    conn.executescript("""
        CREATE TABLE IF NOT EXISTS cards(
          q_id TEXT PRIMARY KEY, source TEXT, ref TEXT, due TEXT, idx INTEGER DEFAULT -1,
          reps INTEGER DEFAULT 0, lapses INTEGER DEFAULT 0, last_grade TEXT, last_reviewed TEXT);
        CREATE TABLE IF NOT EXISTS reviews(
          id INTEGER PRIMARY KEY AUTOINCREMENT, q_id TEXT, reviewed_at TEXT, grade TEXT, answer TEXT);
    """)
    return conn


def today() -> datetime.date:
    return datetime.date.today()


def read_jsonl(path: Path) -> List[Dict[str, Any]]:
    rows: List[Dict[str, Any]] = []
    if path.exists():
        with open(path, encoding="utf-8") as handle:
            for line in handle:
                if line.strip():
                    rows.append(json.loads(line))
    return rows


def load_graph() -> Dict[str, Any]:
    """Return {'pillars': [...], 'talk_pillars': {talk_id: [pillar ids]}} or empty structures."""
    path = DATA / "concept_graph.json"
    if not path.exists():
        return {"pillars": [], "talk_pillars": {}}
    graph = json.loads(path.read_text(encoding="utf-8"))
    talk_pillars: Dict[str, List[str]] = {}
    for pillar in graph.get("pillars", []):
        for entry in pillar.get("talks", []):
            talk_pillars.setdefault(entry["talk_id"], []).append(pillar["id"])
    return {"pillars": graph.get("pillars", []), "talk_pillars": talk_pillars}


def find_pillar(graph: Dict[str, Any], key: str) -> Optional[Dict[str, Any]]:
    for pillar in graph["pillars"]:
        if key in (pillar["id"], str(int(pillar["id"])), pillar.get("slug")):
            return pillar
    return None


def parse_pillar_drills(pillar: Dict[str, Any]) -> List[Dict[str, Any]]:
    """Drill prompts from the chapter, answer keys from pillar_keys/{NN}_key.md."""
    chapters = list((KB / "02_pillars").glob(f"{pillar['id']}_*.md"))
    key_path = KB / "retrieval" / "pillar_keys" / f"{pillar['id']}_key.md"
    if not chapters or not key_path.exists():
        return []
    text = chapters[0].read_text(encoding="utf-8")
    match = re.search(r"^## Prediction & Applied Drills\s*$(.*?)(?=^## |\Z)", text, flags=re.M | re.S)
    prompts: Dict[str, str] = {}
    if match:
        for para in re.split(r"\n\s*\n", match.group(1)):
            found = re.match(r"\s*(?:[-*]\s*)?\*\*D(\d+)\b[^*]*\*\*\s*(.+)", para.strip(), flags=re.S)
            if found:
                prompts[found.group(1)] = " ".join(found.group(2).split())
    keys: Dict[str, Dict[str, Any]] = {}
    for block in re.split(r"^### D", key_path.read_text(encoding="utf-8"), flags=re.M)[1:]:
        number = re.match(r"(\d+)", block)
        if not number:
            continue
        points = re.search(r"\*\*Key points:\*\*(.*?)(?=\*\*Common traps:\*\*|\*\*Sources:\*\*|\Z)", block, flags=re.S)
        traps = re.search(r"\*\*Common traps:\*\*(.*?)(?=\*\*Sources:\*\*|\Z)", block, flags=re.S)
        sources = re.search(r"\*\*Sources:\*\*(.*)", block, flags=re.S)
        bullets = lambda s: [b.strip() for b in re.findall(r"^\s*[-*]\s+(.+)$", s.group(1) if s else "", flags=re.M)]
        keys[number.group(1)] = {"key_points": bullets(points), "common_traps": bullets(traps),
                                 "sources": " ".join(sources.group(1).split()) if sources else ""}
    drills = []
    for number, prompt in sorted(prompts.items(), key=lambda kv: int(kv[0])):
        if number in keys:
            drills.append({"q_id": f"p{pillar['id']}-d{number}", "prompt": prompt, "pillar": pillar["id"], **keys[number]})
    return drills


def load_all_cards() -> Dict[str, Dict[str, Any]]:
    """q_id -> {prompt, key_points, common_traps, source, ref, pillars, kind}."""
    graph = load_graph()
    questions = {q["q_id"]: q for q in read_jsonl(KB / "retrieval" / "questions.jsonl")}
    rubrics = {r["q_id"]: r for r in read_jsonl(KB / "retrieval" / "rubrics.jsonl")}
    cards: Dict[str, Dict[str, Any]] = {}
    for q_id, q in questions.items():
        rubric = rubrics.get(q_id)
        if not rubric:
            continue
        cards[q_id] = {"q_id": q_id, "prompt": q["prompt"], "type": q["type"], "difficulty": q["difficulty"],
                       "source": "talk", "ref": q["talk_id"], "pillars": graph["talk_pillars"].get(q["talk_id"], []),
                       "key_points": rubric["key_points"], "common_traps": rubric["common_traps"],
                       "timestamps": rubric["source_timestamps"]}
    for pillar in graph["pillars"]:
        for drill in parse_pillar_drills(pillar):
            cards[drill["q_id"]] = {"q_id": drill["q_id"], "prompt": drill["prompt"], "type": "drill", "difficulty": "hard",
                                    "source": "pillar", "ref": pillar["id"], "pillars": [pillar["id"]],
                                    "key_points": drill["key_points"], "common_traps": drill["common_traps"],
                                    "timestamps": [], "sources": drill["sources"]}
    return cards


def sync_cards(conn: sqlite3.Connection, cards: Dict[str, Dict[str, Any]]) -> None:
    with conn:
        for q_id, card in cards.items():
            conn.execute("INSERT OR IGNORE INTO cards(q_id, source, ref, due, idx) VALUES (?,?,?,?, -1)",
                         (q_id, card["source"], card["ref"], today().isoformat()))


def apply_grade(conn: sqlite3.Connection, q_id: str, grade: str, answer: str) -> Dict[str, Any]:
    row = conn.execute("SELECT * FROM cards WHERE q_id=?", (q_id,)).fetchone()
    if row is None or grade not in ("again", "hard", "good", "easy"):
        raise ValueError("unknown card or grade")
    idx = row["idx"]
    lapses = row["lapses"]
    if grade == "again":
        lapses += 1 if idx >= 0 else 0
        idx, days = 0, 0
    elif grade == "hard":
        idx = max(idx, 0)
        days = INTERVALS[idx]
    elif grade == "good":
        idx = min(idx + 1, len(INTERVALS) - 1)
        days = INTERVALS[idx]
    else:
        idx = min(idx + 2, len(INTERVALS) - 1)
        days = INTERVALS[idx]
    due = (today() + datetime.timedelta(days=days)).isoformat()
    now = datetime.datetime.now().isoformat(timespec="seconds")
    with conn:
        conn.execute("UPDATE cards SET idx=?, due=?, reps=reps+1, lapses=?, last_grade=?, last_reviewed=? WHERE q_id=?",
                     (idx, due, lapses, grade, now, q_id))
        conn.execute("INSERT INTO reviews(q_id, reviewed_at, grade, answer) VALUES (?,?,?,?)", (q_id, now, grade, answer))
    return {"q_id": q_id, "idx": idx, "due": due, "interval_days": days}


def due_card_ids(conn: sqlite3.Connection, cards: Dict[str, Dict[str, Any]], pillar: Optional[str] = None,
                 talk: Optional[str] = None, new_limit: int = 10) -> List[str]:
    rows = conn.execute("SELECT q_id, due, idx FROM cards WHERE due<=? ORDER BY idx DESC, due, q_id", (today().isoformat(),)).fetchall()
    chosen: List[str] = []
    new_count = 0
    for row in rows:
        card = cards.get(row["q_id"])
        if card is None:
            continue
        if pillar and pillar not in card["pillars"]:
            continue
        if talk and card["ref"] != talk and not (card["source"] == "pillar" and talk == card["ref"]):
            continue
        if row["idx"] < 0:
            if new_count >= new_limit:
                continue
            new_count += 1
        chosen.append(row["q_id"])
    return chosen


def pillar_progress(conn: sqlite3.Connection, cards: Dict[str, Dict[str, Any]], graph: Dict[str, Any]) -> Dict[str, Dict[str, Any]]:
    state = {r["q_id"]: r for r in conn.execute("SELECT * FROM cards").fetchall()}
    out: Dict[str, Dict[str, Any]] = {}
    for pillar in graph["pillars"]:
        ids = [q for q, c in cards.items() if pillar["id"] in c["pillars"]]
        total = len(ids)
        score = sum(min(state[q]["idx"] + 1, 5) / 5.0 for q in ids if q in state)
        seen = sum(1 for q in ids if q in state and state[q]["idx"] >= 0)
        due = sum(1 for q in ids if q in state and state[q]["due"] <= today().isoformat())
        out[pillar["id"]] = {"title": pillar["title"], "cards": total, "seen": seen, "due": due,
                             "mastery": round(score / total, 3) if total else 0.0}
    return out


def read_answer() -> str:
    print("Your answer (finish with an empty line):")
    lines: List[str] = []
    while True:
        try:
            line = input("> ")
        except EOFError:
            break
        if not line.strip():
            if lines:
                break
            continue
        lines.append(line)
    return "\n".join(lines)


def video_url_for(talk_id: str) -> Optional[str]:
    import sqlite3 as _sqlite
    path = DATA / "pipeline.db"
    if not path.exists():
        return None
    conn = _sqlite.connect(path)
    row = conn.execute("SELECT r.url FROM talks t JOIN recordings r ON r.rec_id=t.primary_rec_id WHERE t.talk_id=?", (talk_id,)).fetchone()
    conn.close()
    return row[0] if row else None


def timestamp_link(url: Optional[str], stamp: str) -> str:
    match = re.fullmatch(r"\[(\d+):(\d{2})\]", stamp)
    if not url or not match:
        return stamp
    return f"{stamp} {url}&t={int(match.group(1)) * 60 + int(match.group(2))}s"


def run_session(conn: sqlite3.Connection, cards: Dict[str, Dict[str, Any]], ids: List[str]) -> None:
    if not ids:
        print("Nothing due.")
        return
    queue = list(ids)
    done = 0
    print(f"{len(queue)} card(s). Type the answer first; the rubric unlocks after that. Grades: 1 again, 2 hard, 3 good, 4 easy, q quit.\n")
    while queue:
        q_id = queue.pop(0)
        card = cards[q_id]
        print("-" * 72)
        print(f"[{card['source']} {card['ref']}] ({card['type']}, {card['difficulty']})  {q_id}")
        print(card["prompt"], "\n")
        answer = read_answer()
        if not answer:
            print("No answer typed. Stopping.")
            return
        print("\nKEY POINTS")
        for point in card["key_points"]:
            print(f"  - {point}")
        print("COMMON TRAPS")
        for trap in card["common_traps"]:
            print(f"  - {trap}")
        if card.get("timestamps"):
            url = video_url_for(card["ref"]) if card["source"] == "talk" else None
            print("SOURCES: " + "  ".join(timestamp_link(url, s) for s in card["timestamps"]))
        elif card.get("sources"):
            print("SOURCES: " + card["sources"])
        while True:
            try:
                grade_in = input("\nGrade [1 again / 2 hard / 3 good / 4 easy / q quit]: ").strip().lower()
            except EOFError:
                grade_in = "q"
            if grade_in == "q":
                print(f"Reviewed {done} card(s).")
                return
            if grade_in in GRADES:
                break
        result = apply_grade(conn, q_id, GRADES[grade_in], answer)
        done += 1
        print(f"-> next review in {result['interval_days']} day(s) ({result['due']})")
        if GRADES[grade_in] == "again":
            queue.append(q_id)
    print(f"\nSession complete: {done} review(s).")


def bar(fraction: float, width: int = 24) -> str:
    filled = int(round(fraction * width))
    return "[" + "#" * filled + "." * (width - filled) + f"] {fraction * 100:3.0f}%"


def cmd_stats(conn: sqlite3.Connection, cards: Dict[str, Dict[str, Any]], graph: Dict[str, Any]) -> None:
    rows = conn.execute("SELECT idx, due FROM cards").fetchall()
    total = len(rows)
    new = sum(1 for r in rows if r["idx"] < 0)
    mature = sum(1 for r in rows if r["idx"] >= 3)
    due = sum(1 for r in rows if r["due"] <= today().isoformat())
    reviews = conn.execute("SELECT count(*) FROM reviews").fetchone()[0]
    print(f"cards={total} new={new} learning={total - new - mature} mature(21d+)={mature} due_now={due} reviews={reviews}")
    for pid, info in pillar_progress(conn, cards, graph).items():
        print(f"  {pid} {info['title'][:38]:38} {bar(info['mastery'])}  cards={info['cards']} due={info['due']}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    review = sub.add_parser("review", help="spaced-repetition session on due cards")
    review.add_argument("--pillar")
    review.add_argument("--talk")
    review.add_argument("--limit", type=int, default=20)
    review.add_argument("--new", type=int, default=10, help="max new cards per session")
    drill = sub.add_parser("drill", help="drill one pillar (all its cards, due or not)")
    drill.add_argument("pillar", nargs="?")
    sub.add_parser("stats", help="mastery overview")
    args = parser.parse_args()

    conn = connect_mastery()
    cards = load_all_cards()
    graph = load_graph()
    sync_cards(conn, cards)
    if args.command == "stats":
        cmd_stats(conn, cards, graph)
        return 0
    if args.command == "review":
        pillar = None
        if args.pillar:
            found = find_pillar(graph, args.pillar)
            if not found:
                print(f"Unknown pillar {args.pillar!r}")
                return 2
            pillar = found["id"]
        ids = due_card_ids(conn, cards, pillar=pillar, talk=args.talk, new_limit=args.new)[:args.limit]
        run_session(conn, cards, ids)
        return 0
    if not args.pillar:
        print("Pillars:")
        for pillar in graph["pillars"]:
            print(f"  {pillar['id']}  {pillar.get('slug')}  {pillar['title']}")
        return 0
    found = find_pillar(graph, args.pillar)
    if not found:
        print(f"Unknown pillar {args.pillar!r}")
        return 2
    ids = sorted(q for q, c in cards.items() if found["id"] in c["pillars"])
    ids.sort(key=lambda q: (cards[q]["source"] != "pillar", q))
    run_session(conn, cards, ids)
    return 0


if __name__ == "__main__":
    sys.exit(main())
