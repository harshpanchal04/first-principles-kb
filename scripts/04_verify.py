#!/usr/bin/env python3.12
"""Stage 2b: deterministic QA gate. Disk is the only evidence; agent replies are never trusted."""
import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from common import (DATA, KB, ROOT, TS_RE, atomic_write, connect, fmt_hms, now_utc, read_jsonl, talk_paths,
                    ts_to_sec)
from spec import (HYPOTHESIS_LABELS, PILLAR_DRILLS, PILLAR_MIN_CITATIONS, PILLAR_MIN_WORDS, PILLAR_SECTIONS, PRINCIPLE_LABELS,
                  INVERSION_HEADERS, INVERSION_ROWS, MERMAID_TYPES, REGIMES, T1_CITED_RATIO_MIN,
                  T1_HEADER_FIELDS, T1_SECTIONS, CITED_RATIO_MIN, COMMON_T12, DIFFICULTIES, LEDGER_RANGE, LEDGER_WINDOW, MAX_WORDS_T3, MIN_WORDS,
                  NOT_ESTABLISHED, PROVENANCE_FIELDS, QUESTION_COUNTS, QUESTION_TYPES, SCHEMA_SECTIONS,
                  SPEAKER_CLAIM_MIN, T3_SECTIONS)

PLACEHOLDER_RES = [r"\bTODO\b", r"\bTBD\b", r"lorem ipsum", r"\[MM:SS\]", r"\bXX:XX\b", r"\{\{", r"\}\}",
                   r"<analysis", r"<one claim", r"<6 to 25", r"<speaker", r"<mechanism", r"<what ", r"\bplaceholder\b",
                   r"<\.\.\.>", r"\[\.\.\.\]", r"\bINSERT\b", r"<one sentence", r"<one or two"]
WORD_RE = re.compile(r"[\w'’-]+", re.UNICODE)


def norm(text: str) -> str:
    return " ".join(re.sub(r"[^\w]+", " ", text.lower(), flags=re.UNICODE).replace("_", " ").split())


def split_sections(text: str) -> Tuple[str, Dict[str, str], List[str]]:
    sections: Dict[str, str] = {}
    order: List[str] = []
    title = ""
    current: Optional[str] = None
    buf: List[str] = []
    for line in text.splitlines():
        if line.startswith("# ") and not title:
            title = line[2:].strip()
        elif line.startswith("## "):
            if current is not None:
                sections[current] = "\n".join(buf)
            current = line[3:].strip()
            order.append(current)
            buf = []
        elif current is not None:
            buf.append(line)
    if current is not None:
        sections[current] = "\n".join(buf)
    return title, sections, order


def find_section(sections: Dict[str, str], name: str) -> Optional[str]:
    for key, body in sections.items():
        if key.strip().lower() == name.lower():
            return body
    return None


def words(text: str) -> int:
    return len(WORD_RE.findall(text))


def check_timestamps(text: str, duration: int, errors: List[str], label: str) -> List[int]:
    found = []
    for match in TS_RE.finditer(text):
        sec = ts_to_sec(match.group(1), match.group(2))
        found.append(sec)
        if sec > duration + 3:
            errors.append(f"{label}: timestamp [{match.group(1)}:{match.group(2)}] is beyond duration {fmt_hms(duration)}")
    return found


def parse_ledger(body: str) -> List[List[str]]:
    rows = []
    for line in body.splitlines():
        line = line.strip()
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if len(cells) < 4 or set("".join(cells)) <= set("-: "):
            continue
        if cells[1].lower() in ("timestamp", "time"):
            continue
        rows.append(cells)
    return rows


MERMAID_BLOCK_RE = re.compile(r"```mermaid\s*\n(.*?)\n```", re.S)
EDGE_RE = re.compile(r"(-->|---|-\.->|==>|--[ox]|->>|-->>)")


def check_mermaid(block: str) -> List[str]:
    """Static check only (no Mermaid parser offline): diagram type, edges, quoted labels, balanced quotes."""
    errs: List[str] = []
    lines = [ln for ln in block.splitlines() if ln.strip() and not ln.strip().startswith("%%")]
    if not lines:
        return ["mermaid block is empty"]
    first = lines[0].strip()
    kind = next((t for t in MERMAID_TYPES if first == t or first.startswith(t + " ")), None)
    if kind is None:
        return [f"mermaid block starts with unsupported type {first!r}"]
    edges = sum(len(EDGE_RE.findall(ln)) for ln in lines[1:])
    if edges < 3:
        errs.append(f"mermaid diagram has {edges} edges, need at least 3")
    for ln in lines[1:]:
        if ln.count('"') % 2:
            errs.append(f"mermaid line has unbalanced quotes: {ln.strip()[:60]}")
        if kind in ("flowchart", "graph"):
            stripped = ln.strip()
            if stripped.startswith(("classDef", "class ", "style ", "linkStyle", "end", "subgraph", "direction")):
                continue
            if re.search(r"\b[A-Za-z_]\w*\s*(?:\(\(|\[\[|\[|\(|\{)\s*(?!\")[^\s\"\]\)\}]", stripped):
                errs.append(f"mermaid node label not quoted: {stripped[:60]}")
            if re.search(r"\|[^|\"]+\|", stripped):
                errs.append(f"mermaid edge label not quoted: {stripped[:60]}")
    return errs


def verify_t1(talk: Dict[str, Any], rec: Dict[str, Any], ext: Dict[str, Any], text: str, segments: List[Dict[str, Any]],
              paths: Dict[str, Any]) -> Tuple[List[str], List[str], int]:
    errors: List[str] = []
    warnings: List[str] = []
    duration = talk["duration_sec"]
    schema = ext["schema_type"] or "A"
    for pattern in PLACEHOLDER_RES:
        if re.search(pattern, text, flags=re.IGNORECASE if pattern.startswith("<") or pattern == r"\bplaceholder\b" else 0):
            errors.append(f"placeholder text matched {pattern!r}")
    if "Speaker Claim" in text:
        errors.append("'Speaker Claim' prefix is not allowed in the v2 card format")
    for ln in text.splitlines():
        if "Extractor Note" in ln and not ln.lstrip().startswith("> **Extractor Note:**"):
            errors.append(f"Extractor Note outside a '> **Extractor Note:**' callout: {ln.strip()[:60]}")
            break
    lines = text.splitlines()
    if not lines or not lines[0].startswith("# "):
        errors.append("first line must be '# Title'")
    header_line = next((ln for ln in lines[1:6] if ln.startswith("**Speaker:**")), "")
    fields = {m.group(1).strip(): m.group(2).strip() for m in re.finditer(r"\*\*([^*:]+):\*\*\s*([^|]*?)\s*(?=\||$)", header_line)}
    for name in T1_HEADER_FIELDS:
        if not fields.get(name):
            errors.append(f"header field '{name}' missing or empty")
    expect = {"Duration": talk["duration_str"], "URL": rec["url"], "Captions": rec["caption_source"],
              "Visual Dependency": rec["visual_dependency"], "Schema": schema}
    for name, value in expect.items():
        if fields.get(name) and fields[name] != str(value):
            errors.append(f"header '{name}' is {fields[name]!r}, database says {value!r}")
    if fields.get("System Regime") and fields["System Regime"] not in REGIMES:
        errors.append(f"System Regime {fields['System Regime']!r} not one of {REGIMES}")
    thesis = re.search(r"^> \*\*Core Thesis:\*\*\s*(.+)$", text, flags=re.M)
    if not thesis:
        errors.append("missing '> **Core Thesis:**' line")
    elif not 8 <= words(thesis.group(1)) <= 60:
        errors.append(f"Core Thesis has {words(thesis.group(1))} words, need 8 to 60")

    _title, sections, order = split_sections(text)
    for name in T1_SECTIONS:
        if find_section(sections, name) is None:
            errors.append(f"missing section header '## {name}'")
    vmap = find_section(sections, T1_SECTIONS[0]) or ""
    block = MERMAID_BLOCK_RE.search(vmap)
    if not block:
        errors.append("Visual Map has no ```mermaid block")
    else:
        errors.extend(check_mermaid(block.group(1)))
    # inversion table: first table whose header matches the three required columns
    inversion_rows: List[List[str]] = []
    in_table = False
    for ln in text.splitlines():
        cells = [c.strip() for c in ln.strip().strip("|").split("|")] if ln.strip().startswith("|") else []
        if cells and [c for c in cells] == INVERSION_HEADERS:
            in_table = True
            continue
        if in_table:
            if not cells:
                break
            if set("".join(cells)) <= set("-: "):
                continue
            inversion_rows.append(cells)
    if not inversion_rows:
        errors.append("inversion table with the 3 required column headers not found")
    else:
        if not INVERSION_ROWS[0] <= len(inversion_rows) <= INVERSION_ROWS[1]:
            errors.append(f"inversion table has {len(inversion_rows)} rows, need {INVERSION_ROWS[0]} to {INVERSION_ROWS[1]}")
        for idx, row in enumerate(inversion_rows, 1):
            if len(row) != 3 or any(words(c) < 3 for c in row):
                errors.append(f"inversion row {idx}: needs 3 non-trivial cells")
            elif not TS_RE.search(row[2]):
                errors.append(f"inversion row {idx}: anchor cell has no [MM:SS]")
    check_timestamps(text, duration, errors, "card")

    claim_sections = [find_section(sections, T1_SECTIONS[1]) or "", find_section(sections, T1_SECTIONS[2]) or ""]
    substantive = cited = 0
    for body in claim_sections:
        if body.strip().startswith(NOT_ESTABLISHED) and words(body) < 12:
            warnings.append("a claim section is 'Not established'")
            continue
        for block_text in re.split(r"\n\s*\n|\n(?=\s*(?:[-*]|\d+\.)\s)", body):
            block_text = block_text.strip()
            if words(block_text) < 15 or block_text.startswith((">", "#", "|")):
                continue
            substantive += 1
            cited += 1 if TS_RE.search(block_text) else 0
    if substantive and cited / substantive < T1_CITED_RATIO_MIN:
        errors.append(f"only {cited}/{substantive} mechanic/failure bullets cite [MM:SS] (need {T1_CITED_RATIO_MIN:.0%})")
    if not substantive:
        errors.append("no substantive bullets in Core Mechanics or Failure Modes")
    if schema == "C":
        mech = find_section(sections, T1_SECTIONS[1]) or ""
        gaps = re.search(r"Visual Gaps to Watch Directly(.*)$", mech, flags=re.S)
        if not gaps or len(TS_RE.findall(gaps.group(1))) < 2:
            errors.append("Schema C needs a 'Visual Gaps to Watch Directly' subsection with at least 2 timestamps")
    matrix = find_section(sections, T1_SECTIONS[3]) or ""
    questions = re.findall(r"^\s*\d+\.\s+(.+)$", matrix, flags=re.M)
    if len(questions) != 3:
        errors.append(f"See the Matrix has {len(questions)} numbered questions, need exactly 3")
    for q in questions:
        if not q.strip().endswith("?") or words(q) < 8:
            errors.append(f"See the Matrix question must end with '?' and have 8+ words: {q[:50]}")

    details = re.search(r"<details>(.*?)</details>", text, flags=re.S)
    if not details or "Timestamped Evidence Ledger" not in details.group(1) or "<summary>" not in details.group(1):
        errors.append("missing <details><summary>Timestamped Evidence Ledger ...</summary> block")
        rows = []
    else:
        rows = parse_ledger(details.group(1))
    if not LEDGER_RANGE[0] <= len(rows) <= LEDGER_RANGE[1]:
        errors.append(f"ledger has {len(rows)} rows, need {LEDGER_RANGE[0]} to {LEDGER_RANGE[1]}")
    for row in rows:
        ts_match = TS_RE.search(row[1])
        snippet = row[-1].strip().strip('"\u201c\u201d\' ')
        if not ts_match:
            errors.append(f"ledger row {row[0]}: no valid [MM:SS] in time cell")
            continue
        start = ts_to_sec(ts_match.group(1), ts_match.group(2))
        if words(snippet) < 5:
            errors.append(f"ledger row {row[0]}: snippet shorter than 5 words")
            continue
        window = " ".join(s["text"] for s in segments if start + LEDGER_WINDOW[0] <= s["start_sec"] <= start + LEDGER_WINDOW[1])
        if norm(snippet) not in norm(window):
            errors.append(f"ledger row {row[0]} [{ts_match.group(1)}:{ts_match.group(2)}]: snippet not found verbatim in segments near that time")

    body_text = text
    body_text = MERMAID_BLOCK_RE.sub("", body_text)
    body_text = re.sub(r"<details>.*?</details>", "", body_text, flags=re.S)
    body_text = "\n".join(ln for ln in body_text.splitlines() if not ln.startswith(("**Speaker:**", "# ")))
    count = words(body_text.replace(NOT_ESTABLISHED, ""))
    if count < MIN_WORDS[1]:
        errors.append(f"word count {count} below Tier 1 minimum {MIN_WORDS[1]}")
    errors.extend(verify_questions(talk, paths, duration, 1))
    return errors, warnings, count


def verify_talk(talk: Dict[str, Any], rec: Dict[str, Any], ext: Dict[str, Any]) -> Tuple[List[str], List[str], int]:
    errors: List[str] = []
    warnings: List[str] = []
    tier = talk["tier"]
    paths = talk_paths(talk["talk_id"], talk["slug"], tier)
    card = paths["card"]
    if not card.exists():
        return [f"missing card file {card.relative_to(DATA.parent)}"], warnings, 0
    text = card.read_text(encoding="utf-8")
    title, sections, order = split_sections(text)
    duration = talk["duration_sec"]
    if not paths["segments"].exists():
        return ["missing segments file"], warnings, 0
    segments = read_jsonl(paths["segments"])
    if tier == 1:
        return verify_t1(talk, rec, ext, text, segments, paths)

    for pattern in PLACEHOLDER_RES:
        if re.search(pattern, text, flags=re.IGNORECASE if pattern.startswith("<") or pattern in (r"\bplaceholder\b",) else 0):
            errors.append(f"placeholder text matched {pattern!r}")

    required = (COMMON_T12 + SCHEMA_SECTIONS.get(ext["schema_type"] or "A", [])) if tier in (1, 2) else T3_SECTIONS
    for name in required:
        if find_section(sections, name) is None:
            errors.append(f"missing section header '## {name}'")
        elif not find_section(sections, name).strip():
            errors.append(f"empty section '## {name}'")

    prov = find_section(sections, "Provenance") or ""
    fields = {m.group(1).strip(): m.group(2).strip().strip("`") for m in re.finditer(r"^- \*\*([^*]+):\*\*\s*(.+)$", prov, flags=re.M)}
    for name in PROVENANCE_FIELDS:
        if not fields.get(name):
            errors.append(f"provenance field '{name}' missing or empty")
    expect = {"Talk ID": talk["talk_id"], "Verified URL": rec["url"], "Duration": talk["duration_str"],
              "Caption Type": rec["caption_source"], "Visual Flag": rec["visual_dependency"]}
    for name, value in expect.items():
        if fields.get(name) and fields[name] != str(value):
            errors.append(f"provenance '{name}' is {fields[name]!r}, database says {value!r}")
    if fields.get("Model ID") and ext.get("model") and ext["model"] not in fields["Model ID"]:
        errors.append(f"provenance 'Model ID' {fields['Model ID']!r} does not match planned model {ext['model']!r}")

    body_for_count = "\n".join(b for k, b in sections.items() if k.strip().lower() not in ("provenance", "timestamped evidence ledger"))
    body_for_count = body_for_count.replace(NOT_ESTABLISHED, "")
    count = words(body_for_count)
    if count < MIN_WORDS[tier]:
        errors.append(f"word count {count} below Tier {tier} minimum {MIN_WORDS[tier]}")
    if tier == 3 and count > MAX_WORDS_T3:
        errors.append(f"word count {count} above Tier 3 maximum {MAX_WORDS_T3}")

    check_timestamps(text, duration, errors, "card")

    if tier in (1, 2):
        claims = len(re.findall(r"Speaker Claim", text))
        if claims < SPEAKER_CLAIM_MIN[tier]:
            errors.append(f"only {claims} 'Speaker Claim' labels, need {SPEAKER_CLAIM_MIN[tier]}")
        substantive = cited = 0
        for name in SCHEMA_SECTIONS.get(ext["schema_type"] or "A", []):
            body = find_section(sections, name) or ""
            if body.strip().startswith(NOT_ESTABLISHED) and words(body) < 12:
                warnings.append(f"section '{name}' is 'Not established'")
                continue
            for block in re.split(r"\n\s*\n|\n(?=\s*(?:[-*]|\d+\.)\s)", body):
                block = block.strip()
                if words(block) < 15 or re.match(r"^(?:[-*]|\d+\.)?\s*\**Extractor Note", block):
                    continue
                substantive += 1
                if TS_RE.search(block):
                    cited += 1
        ratio = cited / substantive if substantive else 0.0
        if substantive and ratio < CITED_RATIO_MIN:
            errors.append(f"only {cited}/{substantive} claim blocks cite [MM:SS] (need {CITED_RATIO_MIN:.0%})")
        ledger_body = find_section(sections, "Timestamped Evidence Ledger") or ""
        rows = parse_ledger(ledger_body)
        if not LEDGER_RANGE[0] <= len(rows) <= LEDGER_RANGE[1]:
            errors.append(f"ledger has {len(rows)} rows, need {LEDGER_RANGE[0]} to {LEDGER_RANGE[1]}")
        for row in rows:
            ts_match = TS_RE.search(row[1])
            snippet = row[-1].strip().strip('"“”\' ')
            if not ts_match:
                errors.append(f"ledger row {row[0]}: no valid [MM:SS] in timestamp cell")
                continue
            start = ts_to_sec(ts_match.group(1), ts_match.group(2))
            if words(snippet) < 5:
                errors.append(f"ledger row {row[0]}: snippet shorter than 5 words")
                continue
            window = " ".join(s["text"] for s in segments if start + LEDGER_WINDOW[0] <= s["start_sec"] <= start + LEDGER_WINDOW[1])
            if norm(snippet) not in norm(window):
                errors.append(f"ledger row {row[0]} [{ts_match.group(1)}:{ts_match.group(2)}]: snippet not found verbatim in segments near that time")
        q_errors = verify_questions(talk, paths, duration, tier)
        errors.extend(q_errors)
    else:
        mech = find_section(sections, "Mechanisms") or ""
        items = re.findall(r"^\s*\d+\.\s+(.+)$", mech, flags=re.M)
        if len(items) == 1 and NOT_ESTABLISHED in items[0]:
            warnings.append("Mechanisms: not established")
        elif not 3 <= len(items) <= 5:
            errors.append(f"Mechanisms has {len(items)} items, need 3 to 5")
        else:
            for idx, item in enumerate(items, 1):
                if not TS_RE.search(item):
                    errors.append(f"Mechanisms item {idx} has no [MM:SS] anchor")
        tags = re.findall(r"`([^`]+)`", find_section(sections, "Tags") or "")
        if len(tags) < 3:
            errors.append(f"Tags has {len(tags)} tags, need at least 3")
        thesis_words = words(find_section(sections, "Thesis") or "")
        if not 6 <= thesis_words <= 60:
            errors.append(f"Thesis has {thesis_words} words, need 6 to 60")
        if words(find_section(sections, "Promotion Criteria") or "") < 10:
            errors.append("Promotion Criteria shorter than 10 words")
    return errors, warnings, count


def verify_questions(talk: Dict[str, Any], paths: Dict[str, Any], duration: int, tier: int) -> List[str]:
    errors: List[str] = []
    for key in ("questions_part", "rubrics_part"):
        if not paths[key].exists():
            return [f"missing {key.replace('_part', '')} file"]
    try:
        questions = read_jsonl(paths["questions_part"])
        rubrics = read_jsonl(paths["rubrics_part"])
    except json.JSONDecodeError as exc:
        return [f"invalid JSONL: {exc}"]
    applied = [q for q in questions if q.get("type") == "applied"]
    regular = [q for q in questions if q.get("type") != "applied"]
    lo, hi = QUESTION_COUNTS[tier]
    if not lo <= len(regular) <= hi:
        errors.append(f"{len(regular)} non-applied questions, need {lo} to {hi}")
    if tier == 1 and len(applied) != 1:
        errors.append(f"{len(applied)} applied design challenges, need exactly 1")
    if tier == 2 and applied:
        errors.append("Tier 2 must not include an applied question")
    ids = [q.get("q_id") for q in questions]
    if len(set(ids)) != len(ids):
        errors.append("duplicate q_id in questions")
    rubric_ids = {r.get("q_id") for r in rubrics}
    for q in questions:
        for field in ("q_id", "talk_id", "difficulty", "type", "prompt"):
            if not q.get(field):
                errors.append(f"question {q.get('q_id')}: missing field {field}")
        if q.get("talk_id") != talk["talk_id"]:
            errors.append(f"question {q.get('q_id')}: wrong talk_id")
        if q.get("difficulty") not in DIFFICULTIES:
            errors.append(f"question {q.get('q_id')}: bad difficulty {q.get('difficulty')!r}")
        if q.get("type") not in QUESTION_TYPES:
            errors.append(f"question {q.get('q_id')}: bad type {q.get('type')!r}")
        if TS_RE.search(q.get("prompt") or ""):
            errors.append(f"question {q.get('q_id')}: prompt contains a timestamp (spoiler)")
        if q.get("q_id") not in rubric_ids:
            errors.append(f"question {q.get('q_id')}: no rubric row")
    if rubric_ids - set(ids):
        errors.append(f"rubric rows without a question: {sorted(rubric_ids - set(ids))}")
    for r in rubrics:
        if not isinstance(r.get("key_points"), list) or len(r["key_points"]) < 2:
            errors.append(f"rubric {r.get('q_id')}: key_points needs at least 2")
        if not isinstance(r.get("common_traps"), list) or not r["common_traps"]:
            errors.append(f"rubric {r.get('q_id')}: common_traps empty")
        stamps = r.get("source_timestamps")
        if not isinstance(stamps, list) or not stamps:
            errors.append(f"rubric {r.get('q_id')}: source_timestamps empty")
        else:
            for stamp in stamps:
                m = TS_RE.fullmatch(str(stamp))
                if not m:
                    errors.append(f"rubric {r.get('q_id')}: bad timestamp {stamp!r}")
                elif ts_to_sec(m.group(1), m.group(2)) > duration + 3:
                    errors.append(f"rubric {r.get('q_id')}: timestamp {stamp} beyond duration")
    return errors


def rebuild_retrieval(conn) -> Tuple[int, int]:
    q_rows: List[Dict[str, Any]] = []
    r_rows: List[Dict[str, Any]] = []
    for row in conn.execute("SELECT talk_id FROM extractions WHERE qa_status='pass' AND tier IN (1,2) ORDER BY talk_id"):
        talk = conn.execute("SELECT slug,tier FROM talks WHERE talk_id=?", (row["talk_id"],)).fetchone()
        paths = talk_paths(row["talk_id"], talk["slug"], talk["tier"])
        q_rows += read_jsonl(paths["questions_part"])
        r_rows += read_jsonl(paths["rubrics_part"])
    atomic_write(KB / "retrieval" / "questions.jsonl", "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in q_rows))
    atomic_write(KB / "retrieval" / "rubrics.jsonl", "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in r_rows))
    return len(q_rows), len(r_rows)


LINK_RE = re.compile(r"\[([^\]]+)\]\((\.\./01_talks/([0-9a-f]{10})_[^)]*\.md)\)")
LINK_TS_RE = re.compile(r"\]\(\.\./01_talks/([0-9a-f]{10})_[^)]*\.md\)\s*\[(\d{1,3}):([0-5]\d)\]")


def load_pillar_module():
    import importlib.util
    spec = importlib.util.spec_from_file_location("pillars06", str(Path(__file__).with_name("06_pillars.py")))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def talk_facts(conn) -> Dict[str, Dict[str, Any]]:
    facts = {}
    for row in conn.execute("""SELECT t.talk_id, t.slug, t.duration_sec FROM talks t JOIN extractions e ON e.talk_id=t.talk_id
                               WHERE t.tier=1 AND e.status='qa_pass'"""):
        card = talk_paths(row["talk_id"], row["slug"], 1)["card"]
        facts[row["talk_id"]] = {"duration": row["duration_sec"], "card": card,
                                 "card_text": card.read_text(encoding="utf-8"), "file": card.name}
    return facts


def check_citations(text: str, facts: Dict[str, Dict[str, Any]], errors: List[str], label: str) -> int:
    """Every ../01_talks link must resolve to a passing card; every timestamp after a link must exist in that card."""
    for match in LINK_RE.finditer(text):
        if match.group(3) not in facts or Path(match.group(2)).name != facts[match.group(3)]["file"]:
            errors.append(f"{label}: link target {match.group(2)} is not a passing Tier 1 card")
    cited = 0
    for match in LINK_TS_RE.finditer(text):
        info = facts.get(match.group(1))
        if not info:
            continue
        sec = ts_to_sec(match.group(2), match.group(3))
        stamp = f"[{match.group(2)}:{match.group(3)}]"
        cited += 1
        if sec > info["duration"] + 3:
            errors.append(f"{label}: {stamp} after talk {match.group(1)} is beyond its duration")
        elif stamp not in info["card_text"]:
            errors.append(f"{label}: {stamp} cited for talk {match.group(1)} does not appear in that card")
    return cited


def verify_pillars(conn) -> int:
    mod = load_pillar_module()
    errors = [f"graph: {e}" for e in mod.check(conn)]
    facts = talk_facts(conn)
    concept, prereq = mod.load_graphs()
    by_id = {p["id"]: p for p in concept["pillars"]}
    failed = 0
    for pillar in concept["pillars"]:
        errs: List[str] = []
        label = f"pillar {pillar['id']}"
        path = KB / "02_pillars" / f"{pillar['id']}_{pillar['slug']}.md"
        key_path = KB / "retrieval" / "pillar_keys" / f"{pillar['id']}_key.md"
        if not path.exists():
            errs.append("missing chapter file")
        else:
            text = path.read_text(encoding="utf-8")
            _t, sections, _o = split_sections(text)
            for pattern in PLACEHOLDER_RES:
                if re.search(pattern, text, flags=re.IGNORECASE if pattern.startswith("<") else 0):
                    errs.append(f"placeholder matched {pattern!r}")
            for name in PILLAR_SECTIONS:
                if find_section(sections, name) is None:
                    errs.append(f"missing section '## {name}'")
            block = MERMAID_BLOCK_RE.search(find_section(sections, PILLAR_SECTIONS[0]) or "")
            if not block:
                errs.append("System Map has no mermaid block")
            else:
                errs.extend(check_mermaid(block.group(1)))
            body = MERMAID_BLOCK_RE.sub("", text)
            if words(body) < PILLAR_MIN_WORDS:
                errs.append(f"word count {words(body)} below {PILLAR_MIN_WORDS}")
            cited = check_citations(text, facts, errs, "chapter")
            if cited < PILLAR_MIN_CITATIONS:
                errs.append(f"only {cited} link+timestamp citations, need {PILLAR_MIN_CITATIONS}")
            linked_ids = {m.group(3) for m in LINK_RE.finditer(text)}
            for entry in pillar["talks"]:
                if entry["role"] == "core" and entry["talk_id"] not in linked_ids:
                    errs.append(f"core talk {entry['talk_id']} is never linked")
            prereq_section = find_section(sections, PILLAR_SECTIONS[1]) or ""
            for a, b in prereq["edges"]:
                if b == pillar["id"] and f"{a}_{by_id[a]['slug']}.md" not in prereq_section:
                    errs.append(f"Prerequisites section does not link prerequisite pillar {a}")
            drills = re.findall(r"^\s*\*\*D(\d+) \((prediction|applied)\)\.\*\*\s*(.+)", find_section(sections, PILLAR_SECTIONS[5]) or "", flags=re.M)
            numbers = [int(d[0]) for d in drills]
            if not PILLAR_DRILLS[0] <= len(drills) <= PILLAR_DRILLS[1] or numbers != list(range(1, len(drills) + 1)):
                errs.append(f"drills {numbers}: need {PILLAR_DRILLS[0]} to {PILLAR_DRILLS[1]} numbered from D1")
            if not key_path.exists():
                errs.append("missing answer key file")
            else:
                key_text = key_path.read_text(encoding="utf-8")
                blocks = {m.group(1): m.group(2) for m in re.finditer(r"^### D(\d+)\s*\n(.*?)(?=^### D|\Z)", key_text, flags=re.M | re.S)}
                for n in numbers:
                    blk = blocks.get(str(n))
                    if blk is None:
                        errs.append(f"answer key missing '### D{n}'")
                        continue
                    pts = re.search(r"\*\*Key points:\*\*(.*?)(?=\*\*Common traps:\*\*|\Z)", blk, flags=re.S)
                    trp = re.search(r"\*\*Common traps:\*\*(.*?)(?=\*\*Sources:\*\*|\Z)", blk, flags=re.S)
                    src = re.search(r"\*\*Sources:\*\*(.*)", blk, flags=re.S)
                    if len(re.findall(r"^\s*[-*]\s+", pts.group(1) if pts else "", flags=re.M)) < 2:
                        errs.append(f"key D{n}: needs at least 2 key points")
                    if not re.search(r"^\s*[-*]\s+", trp.group(1) if trp else "", flags=re.M):
                        errs.append(f"key D{n}: needs at least 1 common trap")
                    if not src or not LINK_TS_RE.search(src.group(1)):
                        errs.append(f"key D{n}: Sources needs a talk link with a timestamp")
                    elif check_citations(src.group(1), facts, errs, f"key D{n}") == 0:
                        errs.append(f"key D{n}: no verifiable source citation")
                extra = set(blocks) - {str(n) for n in numbers}
                if extra:
                    errs.append(f"answer key has blocks without drills: {sorted(extra)}")
        failed += bool(errs)
        print(f"{'FAIL' if errs else 'PASS'} pillar {pillar['id']} {pillar['title'][:50]}")
        for e in errs:
            print(f"      - {e}")
    for e in errors:
        print(f"GRAPH FAIL: {e}")
    print(f"\nPILLARS: {len(concept['pillars']) - failed}/{len(concept['pillars'])} passed, graph errors={len(errors)}")
    return 0 if not failed and not errors else 1


def verify_synthesis(conn) -> int:
    facts = talk_facts(conn)
    problems: List[str] = []

    def blocks_of(path: Path, prefix: str) -> List[Tuple[str, str]]:
        if not path.exists():
            problems.append(f"missing {path.relative_to(ROOT)}")
            return []
        text = path.read_text(encoding="utf-8")
        for pattern in PLACEHOLDER_RES:
            if re.search(pattern, text, flags=re.IGNORECASE if pattern.startswith("<") else 0):
                problems.append(f"{path.name}: placeholder matched {pattern!r}")
        return [(m.group(1), m.group(2)) for m in re.finditer(rf"^### ({prefix}\d+\..*?)\n(.*?)(?=^### |\Z)", text, flags=re.M | re.S)]

    principles = blocks_of(KB / "03_synthesis" / "PRINCIPLE_LIBRARY.md", "P")
    if not principles:
        problems.append("no principle blocks '### P1. Title' found")
    for title, body in principles:
        for label in PRINCIPLE_LABELS:
            if f"**{label}:**" not in body:
                problems.append(f"{title[:40]}: missing **{label}:**")
        distinct = {m.group(1) for m in LINK_RE.finditer(body.replace("](../01_talks", "](../01_talks"))}
        foundational = "Foundational proof" in body
        if len(distinct) < 2 and not foundational:
            problems.append(f"{title[:40]}: needs links to at least 2 talks (or the words 'Foundational proof')")
        check_citations(body, facts, problems, title[:40])
        diag = re.search(r"\*\*Diagnostic question:\*\*\s*(.+)", body)
        if diag and not diag.group(1).strip().endswith("?"):
            problems.append(f"{title[:40]}: diagnostic question must end with '?'")
    hypotheses = blocks_of(KB / "03_synthesis" / "CROSS_DOMAIN_HYPOTHESES.md", "H")
    if not hypotheses:
        problems.append("no hypothesis blocks '### H1. Title' found")
    for title, body in hypotheses:
        for label in HYPOTHESIS_LABELS:
            if f"**{label}:**" not in body:
                problems.append(f"{title[:40]}: missing **{label}:**")
        tag = re.search(r"\*\*Label:\*\*\s*(\w+)", body)
        if tag and tag.group(1) not in ("Demonstrated", "Hypothesis"):
            problems.append(f"{title[:40]}: Label must be Demonstrated or Hypothesis")
        if check_citations(body, facts, problems, title[:40]) < 2:
            problems.append(f"{title[:40]}: needs at least 2 link+timestamp citations")
    start = KB / "00_START_HERE.md"
    if not start.exists():
        problems.append("missing kb/00_START_HERE.md")
    else:
        mod = load_pillar_module()
        concept, prereq = mod.load_graphs()
        order = mod.topological_order(prereq["nodes"], prereq["edges"])
        text = start.read_text(encoding="utf-8")
        positions = [text.find(f"02_pillars/{pid}_") for pid in order]
        if -1 in positions or positions != sorted(positions):
            problems.append("START_HERE does not list all pillars in topological order")
        for row in conn.execute("""SELECT t.talk_id FROM talks t JOIN extractions e ON e.talk_id=t.talk_id JOIN recordings r ON r.rec_id=t.primary_rec_id
                                   WHERE t.tier=1 AND e.status='qa_pass' AND r.visual_dependency='high'"""):
            if row["talk_id"] not in text:
                problems.append(f"START_HERE direct-watch list is missing visual-high talk {row['talk_id']}")
    for p in problems:
        print("  -", p)
    print(f"SYNTHESIS: principles={len(principles)} hypotheses={len(hypotheses)} problems={len(problems)}")
    return 0 if not problems else 1


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--pilot", action="store_true")
    parser.add_argument("--tier", type=int, action="append", choices=[1, 2, 3])
    parser.add_argument("--jobs", help="comma-separated job ids")
    parser.add_argument("--all", action="store_true")
    parser.add_argument("--pillars", action="store_true", help="verify pillar chapters, keys and graphs")
    parser.add_argument("--synthesis", action="store_true", help="verify principle library, hypotheses and START_HERE")
    args = parser.parse_args()
    conn = connect()
    if args.pillars:
        return verify_pillars(conn)
    if args.synthesis:
        return verify_synthesis(conn)
    clauses, params = ["e.status IN ('planned','dispatched','qa_fail','qa_pass')"], []
    if args.pilot:
        clauses.append("t.pilot=1")
    if args.tier:
        clauses.append(f"t.tier IN ({','.join('?' * len(args.tier))})")
        params += args.tier
    if args.jobs:
        ids = args.jobs.split(",")
        clauses.append(f"e.job_id IN ({','.join('?' * len(ids))})")
        params += ids
    rows = conn.execute(f"""SELECT t.talk_id FROM talks t JOIN extractions e ON e.talk_id=t.talk_id
                            WHERE {' AND '.join(clauses)} ORDER BY t.tier, t.talk_id""", params).fetchall()
    passed = failed = 0
    report: List[Dict[str, Any]] = []
    stamp = now_utc()
    for row in rows:
        talk = dict(conn.execute("SELECT * FROM talks WHERE talk_id=?", (row["talk_id"],)).fetchone())
        rec = dict(conn.execute("SELECT * FROM recordings WHERE rec_id=?", (talk["primary_rec_id"],)).fetchone())
        ext = dict(conn.execute("SELECT * FROM extractions WHERE talk_id=?", (talk["talk_id"],)).fetchone())
        errors, warnings, count = verify_talk(talk, rec, ext)
        ok = not errors
        passed += ok
        failed += not ok
        with conn:
            conn.execute("INSERT INTO qa_results(talk_id,run_at,passed,word_count,errors) VALUES (?,?,?,?,?)",
                         (talk["talk_id"], stamp, 1 if ok else 0, count, json.dumps(errors)))
            conn.execute("UPDATE extractions SET status=?, qa_status=?, updated_at=? WHERE talk_id=?",
                         ("qa_pass" if ok else "qa_fail", "pass" if ok else "fail", stamp, talk["talk_id"]))
        report.append({"talk_id": talk["talk_id"], "tier": talk["tier"], "title": talk["title"], "passed": ok,
                       "words": count, "errors": errors, "warnings": warnings, "job_id": ext["job_id"],
                       "attempts": ext["attempts"]})
        print(f"{'PASS' if ok else 'FAIL'} {talk['talk_id']} T{talk['tier']} words={count} attempts={ext['attempts']} | {talk['title'][:60]}")
        for err in errors:
            print(f"      - {err}")
        for warn in warnings:
            print(f"      ~ {warn}")
    nq, nr = rebuild_retrieval(conn)
    atomic_write(DATA / "qa_report.json", json.dumps(report, indent=2, ensure_ascii=False))
    skipped = conn.execute("SELECT talk_id,status FROM extractions WHERE status LIKE 'skipped%'").fetchall()
    total = passed + failed
    print(f"\nQA: {passed}/{total} passed ({(100.0 * passed / total) if total else 0:.0f}%)  failed={failed}  "
          f"skipped(no transcript/needs review)={len(skipped)}  retrieval rows: questions={nq} rubrics={nr}")
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
