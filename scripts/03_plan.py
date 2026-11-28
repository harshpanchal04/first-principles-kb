#!/usr/bin/env python3.12
"""Stage 2a: classify schema, budget tokens, route to agents, write job files and prompts."""
import argparse
import json
import re
import sys
from collections import Counter
from typing import Any, Dict, List, Optional

from common import DATA, KB, atomic_write, connect, estimate_tokens, now_utc, talk_paths
from spec import (COMMON_T12, DEEP_MODEL, FAST_MODEL, LEDGER_RANGE, MAX_WORDS_T3, MIN_WORDS, NOT_ESTABLISHED,
                  PROVENANCE_FIELDS, QUESTION_COUNTS, SCHEMA_GUIDE, SCHEMA_SECTIONS, T3_SECTIONS)

CHUNK_TOKENS = 12000
SPLIT_NOTES_TOKENS = 90000
BATCH_LIMIT = 80000
BATCH_OVERHEAD = 2500
OUTPUT_ALLOWANCE = 700
THEORY_CUES = ["theory", "calculus", "proof", "algebra", "category", "mathematics", "philosoph", "oral history",
               "interview", "conversation", "essence", "metaphor", "politic", "economic", "copyright", "ethic",
               "history of", "bad idea", "consider", "what is", "why ", "differentiation", "foundations", "conjecture"]


def classify_schema(talk: Dict[str, Any], rec: Dict[str, Any], overrides: Dict[str, str]) -> str:
    if talk["talk_id"] in overrides:
        return overrides[talk["talk_id"]]
    if rec["visual_dependency"] == "high":
        return "C"
    title = talk["title"].lower()
    if any(cue in title for cue in THEORY_CUES):
        return "B"
    return "A"


def route_agent(talk: Dict[str, Any], rec: Dict[str, Any], schema: str) -> str:
    if talk["tier"] == 1:
        return "deep-extractor"
    if talk["tier"] == 2:
        complex_talk = schema in ("B", "C") or (rec["est_tokens"] or 0) > 25000 or rec["visual_dependency"] == "high"
        return "deep-extractor" if complex_talk else "fast-extractor"
    return "fast-extractor"


def split_parts(talk: Dict[str, Any], rec: Dict[str, Any]) -> List[str]:
    """Split the transcript at paragraph (anchor) boundaries so each part stays readable in one Read call."""
    paths = talk_paths(talk["talk_id"], talk["slug"], talk["tier"])
    text = paths["transcript"].read_text(encoding="utf-8")
    header, _, body = text.partition("\n\n")
    paragraphs = [p for p in body.split("\n\n") if p.strip()]
    parts: List[List[str]] = [[]]
    size = 0
    for para in paragraphs:
        tokens = estimate_tokens(para)
        if size + tokens > CHUNK_TOKENS and parts[-1]:
            parts.append([])
            size = 0
        parts[-1].append(para)
        size += tokens
    out: List[str] = []
    for idx, chunk in enumerate(parts, 1):
        path = DATA / "chunks" / f"{talk['talk_id']}_p{idx:02d}.txt"
        first_anchor = re.match(r"\[(\d+:\d{2})\]", chunk[0])
        head = (f"TITLE: {talk['title']}\nTALK_ID: {talk['talk_id']}\nPART {idx} OF {len(parts)}"
                f" (starts at [{first_anchor.group(1) if first_anchor else '00:00'}])\n\n")
        atomic_write(path, head + "\n\n".join(chunk) + "\n")
        out.append(str(path.relative_to(DATA.parent)))
    return out


def rel(path) -> str:
    return str(path.relative_to(DATA.parent))


COMMON_RULES = f"""## Hard rules
1. Use only the transcript parts listed below. Do not use outside knowledge for any claim. If the talk does not support a section, write exactly: {NOT_ESTABLISHED}.
2. Timestamps: write `[MM:SS]` as in the transcript anchors, for example `[04:15]`, where MM is total minutes (a talk at 1 h 5 min is `[65:00]`). Use only anchors that appear in the transcript, or an anchor plus the seconds you can place from reading. Never exceed the talk duration.
3. Mark every statement as **Speaker Claim:** (the speaker said it) or **Extractor Note:** (your own link, inference or caveat). Every Speaker Claim paragraph or bullet that makes a technical claim must end with at least one `[MM:SS]`.
4. Preserve exact equations, data structures, real numbers, product names, historical bugs and dates the speaker gives.
5. Captions are auto-generated unless the Caption Type says manual. Names and jargon may be mis-transcribed. If a term looks wrong, quote it as heard and add an Extractor Note.
6. No placeholders: never write TODO, TBD, lorem, XX:XX, angle-bracket fillers, or a literal `[MM:SS]`.
7. Write files with the Write tool only, at the exact paths given. Write complete files in one call each. Do not create other files, except the working notes named below if any.
8. When done, reply with one line: the job id and the list of files written. A deterministic checker (`scripts/04_verify.py`) will read the files from disk; your reply is not accepted as proof.
"""


def card_template(talk: Dict[str, Any], rec: Dict[str, Any], schema: str, model_id: str) -> str:
    sections = SCHEMA_SECTIONS[schema]
    body = "\n\n".join(f"## {name}\n<analysis for this section>" for name in sections)
    return f"""# {talk['title']}

## Provenance
- **Talk ID:** `{talk['talk_id']}`
- **Speaker:** <speaker names from the title or transcript, or {NOT_ESTABLISHED}>
- **Verified URL:** {rec['url']}
- **Duration:** {talk['duration_str']}
- **Caption Type:** {rec['caption_source']}
- **Visual Flag:** {rec['visual_dependency']}
- **Model ID:** {model_id}
- **Schema:** {schema}
- **Tier:** {talk['tier']}

{body}

## Timestamped Evidence Ledger
| # | Timestamp | Claim | Verbatim snippet |
|---|-----------|-------|------------------|
| 1 | [04:15] | <one claim in your words> | "<6 to 25 consecutive words copied exactly from the transcript>" |

## Failure Modes & Boundary Conditions
<what breaks, when, and where the speaker says it stops applying, with [MM:SS]>
"""


COMMON_RULES_T1 = f"""## Hard rules
1. Use only the transcript parts listed below. Do not use outside knowledge for any claim. If the talk does not support a part, write exactly: {NOT_ESTABLISHED}.
2. Timestamps: write `[MM:SS]` as in the transcript anchors, for example `[04:15]`, where MM is total minutes (a talk at 1 h 5 min is `[65:00]`). Never exceed the talk duration.
3. A direct statement that ends with `[MM:SS]` is the speaker's claim. Do NOT write the words "Speaker Claim". Use a blockquote callout `> **Extractor Note:** ...` only to flag an inference you made, slide or visual content the transcript does not give, or a garbled auto-caption term. The text "Extractor Note" must never appear outside that exact callout form.
4. Preserve exact equations, data structures, real numbers, product names, historical incidents and dates the speaker gives.
5. Captions are auto-generated unless the Captions field says manual. Names and jargon may be mis-transcribed. Quote a doubtful term as heard and flag it in an Extractor Note.
6. No placeholders: never write TODO, TBD, lorem, XX:XX, angle-bracket fillers, or a literal `[MM:SS]`.
7. Write files with the Write tool only, at the exact paths given. Write each file completely in one call. Do not create other files, except the working notes named below if any.
8. When done, reply with one line: the job id and the files written. A deterministic checker (`scripts/04_verify.py`) reads the files from disk; your reply is not accepted as proof.
"""

T1_GUIDE = {
    "A": "Mechanism talk. In Core Mechanics give the exact mechanism step by step (data structures, algorithms, message flow, numbers). In Failure Modes give the specific orderings or conditions that break it.",
    "B": "Conceptual or theory talk. In Core Mechanics give the argument chain as numbered bullets: premise, the evidence or proof offered, conclusion. Name the central distinction and the axioms. In Failure Modes say where the model breaks.",
    "C": "Visual or live-demo talk. Describe only what the transcript cues show. Core Mechanics must end with a `### Visual Gaps to Watch Directly` subsection: bullets `- [MM:SS] what to watch and why the transcript cannot convey it`, at least 2.",
}


def card_template_t1(talk: Dict[str, Any], rec: Dict[str, Any], schema: str) -> str:
    return f"""# {talk['title']}
**Speaker:** <speaker names from the title or transcript, or {NOT_ESTABLISHED}> | **Duration:** {talk['duration_str']} | **URL:** {rec['url']} | **Captions:** {rec['caption_source']} | **Visual Dependency:** {rec['visual_dependency']} | **Schema:** {schema} | **System Regime:** <exactly one of: Clear, Complicated, Complex, Chaotic, Multi-regime>

> **Core Thesis:** <one razor-sharp sentence of at most 45 words stating the central claim>

## Visual Map (Parts -> Connections -> Pattern)
```mermaid
flowchart TD
    A["first part"] -->|"causes"| B["second part"]
    B --> C["third part"]
    C -->|"feeds back"| A
```

| Conventional Assumption | First-Principles Reality | Concrete Story / Proof Anchor |
| :--- | :--- | :--- |
| <naive intuition> | <what the talk shows is true> | <specific story, bug, number or experiment> [04:15] |

## Core Mechanics & Invariants
- **<Bold lead-in>:** <exact mechanism, equation, data structure, number or incident> [04:15]

## Failure Modes, Incentives & Boundary Conditions
- **<Bold lead-in>:** <where the idea breaks, required assumptions, perverse incentives or delayed feedback loops the speaker discusses> [12:40]

## See the Matrix (3 Questions to Ask in the Wild)
1. <diagnostic question a practitioner asks when inspecting a codebase, system or organization?>
2. <...?>
3. <...?>

<details>
<summary><strong>Timestamped Evidence Ledger (Click to expand)</strong></summary>

| # | Time | Claim | Verbatim Transcript Snippet |
| :--- | :--- | :--- | :--- |
| 1 | [04:15] | <one claim in your words> | "<6 to 25 consecutive words copied exactly from the transcript>" |

</details>
"""


def build_card_prompt_t1(job_id: str, talk: Dict[str, Any], rec: Dict[str, Any], schema: str, agent: str, parts: List[str],
                         prior_errors: Optional[List[str]], card_only: bool) -> str:
    paths = talk_paths(talk["talk_id"], talk["slug"], 1)
    notes = ""
    if len(parts) > 1 and (rec["est_tokens"] or 0) > SPLIT_NOTES_TOKENS:
        notes = (f"\n## Long talk: working notes\nThis talk is over {SPLIT_NOTES_TOKENS} tokens. After each part, write "
                 f"`data/work/{talk['talk_id']}.part<N>.md` with the mechanisms, numbers and anchors you will cite, then build the card from those notes.\n")
    retry = ""
    if prior_errors:
        retry = "\n## Previous attempt failed these deterministic checks. Fix all of them.\n" + "\n".join(f"- {e}" for e in prior_errors) + "\n"
    part_list = "\n".join(f"{i}. `{p}`" for i, p in enumerate(parts, 1))
    old_note = ""
    if card_only:
        old_note = (f"\n## Reformat job\nAn older card for this talk exists at `{rel(paths['card'])}` in a previous format. Read it first, keep its verified facts, "
                    "and rewrite it in the new structure below. Re-check every timestamp and snippet against the transcript. Do not copy any 'Speaker Claim' prefix.\n"
                    "The questions and rubrics already exist and pass QA. Do NOT touch them. Write only the card.\n")
    files = ""
    if not card_only:
        q_lo, q_hi = QUESTION_COUNTS[1]
        files = f"""
## File 2: questions
Path: `{rel(paths['questions_part'])}` (JSON Lines, one object per line, no blank lines)
Write {q_lo} to {q_hi} atomic recall or prediction questions plus 1 applied design challenge (type `applied`). Questions are spoiler-free: they must not state or hint at the answer and must not contain timestamps.
Fields: `q_id` (`{talk['talk_id']}-q1`, `-q2`, ...), `talk_id` (`{talk['talk_id']}`), `difficulty` (easy|medium|hard), `type` (recall|mechanism|boundary|diagnostic|contrast|applied), `prompt`.
Example line:
{{"q_id": "{talk['talk_id']}-q1", "talk_id": "{talk['talk_id']}", "difficulty": "medium", "type": "mechanism", "prompt": "Why does the approach need X before Y, and what breaks if the order is swapped?"}}

## File 3: rubrics
Path: `{rel(paths['rubrics_part'])}` (JSON Lines, one row per question, same `q_id`s)
Fields: `q_id`, `key_points` (list of at least 2 strings), `common_traps` (list of at least 1 string), `source_timestamps` (list of at least 1 string, each within the talk duration).
Every timestamp keeps its square brackets as a JSON string: `"source_timestamps": ["[04:15]", "[12:40]"]`. A bare `04:15` fails the checker.
Example line:
{{"q_id": "{talk['talk_id']}-q1", "key_points": ["point one", "point two"], "common_traps": ["a typical wrong answer"], "source_timestamps": ["[04:15]", "[12:40]"]}}
"""
    return f"""# Job {job_id}: Tier 1 perceptual talk card ({agent}){' [card only]' if card_only else ''}

Talk: **{talk['title']}** ({talk['duration_str']}, {rec['caption_source']} captions, visual dependency {rec['visual_dependency']}, schema {schema}).
Goal: build first-principles visual intuition. Clean prose, no walls of labels. Read the transcript parts in order, then write the files below.
{retry}{old_note}
{COMMON_RULES_T1}
## Transcript parts (read all, in order, with the Read tool)
{part_list}
{notes}
## File 1: the talk card
Path: `{rel(paths['card'])}`
Use this exact structure and these exact headings. Copy Duration, URL, Captions, Visual Dependency and Schema character for character. Fill Speaker and System Regime (Cynefin: Clear, Complicated, Complex, Chaotic, or Multi-regime if the talk spans several).

```markdown
{card_template_t1(talk, rec, schema)}```

Schema {schema} guidance: {T1_GUIDE[schema]}

Requirements:
- Visual Map: a valid Mermaid diagram (flowchart, sequenceDiagram or stateDiagram-v2) of the talk's causal loop, system architecture, or before-versus-after shift, strictly derived from the transcript. At least 3 edges, at most 14 nodes. Every flowchart node label and edge label is in double quotes. No parentheses, quotes, colons or semicolons inside labels.
- Inversion table: 3 to 5 rows. Each anchor cell names a specific story, bug, number or experiment and ends with `[MM:SS]`.
- Core Mechanics and Failure Modes: bullets with a bold lead-in; each bullet ends with `[MM:SS]`.
- See the Matrix: exactly 3 numbered questions, each ending with `?`, each a real-world check a practitioner runs on a codebase, system or organization to spot this pattern.
- At least {MIN_WORDS[1]} words outside the header line, the Mermaid block and the ledger (aim for 900 to 1600).
- Ledger: {LEDGER_RANGE[0]} to {LEDGER_RANGE[1]} rows inside the `<details>` block. Each snippet is copied word for word from the transcript, contiguous, inside one paragraph (do not cross a `[MM:SS]` anchor). The time is the nearest anchor at or before the snippet, at most 90 seconds before it.
{files}"""


def build_card_prompt(job_id: str, talk: Dict[str, Any], rec: Dict[str, Any], schema: str, agent: str,
                      parts: List[str], prior_errors: Optional[List[str]]) -> str:
    model_id = DEEP_MODEL if agent == "deep-extractor" else FAST_MODEL
    paths = talk_paths(talk["talk_id"], talk["slug"], talk["tier"])
    tier = talk["tier"]
    q_lo, q_hi = QUESTION_COUNTS[tier]
    guide = "\n".join(f"- **{name}**: {SCHEMA_GUIDE[schema][name]}" for name in SCHEMA_SECTIONS[schema])
    qn = f"{q_lo} to {q_hi} questions plus 1 applied design challenge (type `applied`)" if tier == 1 else "exactly 3 questions"
    notes = ""
    if len(parts) > 1 and (rec["est_tokens"] or 0) > SPLIT_NOTES_TOKENS:
        notes = (f"\n## Long talk: working notes\nThis talk is over {SPLIT_NOTES_TOKENS} tokens. After reading each part, write "
                 f"`data/work/{talk['talk_id']}.part<N>.md` with the mechanisms, numbers and the anchors you will cite. "
                 "Build the final card from those notes. Keep timestamps from the part files.\n")
    retry = ""
    if prior_errors:
        retry = "\n## Previous attempt failed these deterministic checks. Fix all of them.\n" + "\n".join(f"- {e}" for e in prior_errors) + "\n"
    part_list = "\n".join(f"{i}. `{p}`" for i, p in enumerate(parts, 1))
    return f"""# Job {job_id}: Tier {tier} talk card ({agent})

Talk: **{talk['title']}** ({talk['duration_str']}, {rec['caption_source']} captions, visual flag {rec['visual_dependency']}).
Task: read the transcript parts in order, then write one talk card, a questions file and a rubrics file.
{retry}
{COMMON_RULES}
## Transcript parts (read all, in order, with the Read tool)
{part_list}
{notes}
## File 1: the talk card
Path: `{rel(paths['card'])}`
Use this exact structure. Headings must match exactly. Copy every Provenance line character for character (Talk ID, URL, Duration, Caption Type, Visual Flag, Model ID, Schema, Tier). Do not reword values, for example Caption Type stays `{rec['caption_source']}`. Fill only Speaker.

```markdown
{card_template(talk, rec, schema, model_id)}```

Schema {schema} section guidance:
{guide}

Requirements:
- At least {MIN_WORDS[tier]} words of analysis outside the Provenance block and the ledger table.
- Evidence ledger: {LEDGER_RANGE[0]} to {LEDGER_RANGE[1]} rows. Each snippet is copied word for word from the transcript, contiguous, inside one paragraph (do not cross a `[MM:SS]` anchor). The timestamp is the nearest anchor at or before the snippet, at most 90 seconds before it.
- Distinguish **Speaker Claim:** from **Extractor Note:** throughout.

## File 2: questions
Path: `{rel(paths['questions_part'])}` (JSON Lines, one object per line, no blank lines)
Write {qn}. Questions are spoiler-free: they must not state or hint at the answer, and must not contain timestamps.
Fields: `q_id` (`{talk['talk_id']}-q1`, `-q2`, ...), `talk_id` (`{talk['talk_id']}`), `difficulty` (easy|medium|hard), `type` (recall|mechanism|boundary|diagnostic|contrast|applied), `prompt`.
Example line:
{{"q_id": "{talk['talk_id']}-q1", "talk_id": "{talk['talk_id']}", "difficulty": "medium", "type": "mechanism", "prompt": "Why does the approach need X before Y, and what breaks if the order is swapped?"}}

## File 3: rubrics
Path: `{rel(paths['rubrics_part'])}` (JSON Lines, one row per question, same `q_id`s)
Fields: `q_id`, `key_points` (list of at least 2 strings), `common_traps` (list of at least 1 string), `source_timestamps` (list of `[MM:SS]` strings, at least 1, each within the talk duration).
Every timestamp keeps its square brackets, as a JSON string: `"source_timestamps": ["[04:15]", "[12:40]"]`. A bare `04:15` fails the checker.
Example line:
{{"q_id": "{talk['talk_id']}-q1", "key_points": ["point one", "point two"], "common_traps": ["a typical wrong answer"], "source_timestamps": ["[04:15]", "[12:40]"]}}
"""


def build_batch_prompt(job_id: str, items: List[Dict[str, Any]]) -> str:
    blocks = []
    for item in items:
        talk, rec = item["talk"], item["rec"]
        paths = talk_paths(talk["talk_id"], talk["slug"], 3)
        part_list = "\n".join(f"   {i}. `{p}`" for i, p in enumerate(item["parts"], 1))
        blocks.append(f"### Talk `{talk['talk_id']}`: {talk['title']}\n- Duration {talk['duration_str']}, captions {rec['caption_source']}, "
                      f"visual flag {rec['visual_dependency']}, URL {rec['url']}\n- Transcript parts:\n{part_list}\n- Write the brief to `{rel(paths['card'])}`\n- Provenance values to copy exactly: Talk ID `{talk['talk_id']}`, Verified URL {rec['url']}, Duration {talk['duration_str']}, Caption Type {rec['caption_source']}, Visual Flag {rec['visual_dependency']}, Model ID {FAST_MODEL}, Tier 3. Fill only Speaker.\n")
    first = items[0]
    template = f"""# {{title}}

## Provenance
- **Talk ID:** `{{talk_id}}`
- **Speaker:** <speaker names from the title or transcript, or {NOT_ESTABLISHED}>
- **Verified URL:** {{url}}
- **Duration:** {{duration}}
- **Caption Type:** {{caption type}}
- **Visual Flag:** {{visual flag}}
- **Model ID:** {FAST_MODEL}
- **Tier:** 3

## Thesis
<one sentence, 12 to 40 words>

## Mechanisms
1. <mechanism in one or two sentences, with exact numbers or names> [04:15]
2. <...> [12:40]
3. <...> [23:05]

## Tags
`tag-one`, `tag-two`, `tag-three`

## Promotion Criteria
<one or two sentences: what would justify promoting this talk to Tier 2, and what is still unproven>
"""
    return f"""# Job {job_id}: Tier 3 archive briefs, {len(items)} talks ({'fast-extractor'})

Task: for each talk below, read its transcript parts in order, then write one archive brief of 150 to 250 words (hard limits: {MIN_WORDS[3]} to {MAX_WORDS_T3} words outside Provenance).
Process talks one at a time so details of one talk do not leak into another.

{COMMON_RULES.replace('Mark every statement as **Speaker Claim:** (the speaker said it) or **Extractor Note:** (your own link, inference or caveat). Every Speaker Claim paragraph or bullet that makes a technical claim must end with at least one `[MM:SS]`.', 'Every item under Mechanisms ends with at least one `[MM:SS]` anchor.')}
Template for each brief (replace the angle-bracket parts; keep headings exactly). The Mechanisms list has 3 to 5 numbered items.
If a talk has too little spoken content to support Mechanisms, write one item: `1. {NOT_ESTABLISHED}`.

```markdown
{template}```

## Talks
{chr(10).join(blocks)}
"""


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--pilot", action="store_true")
    parser.add_argument("--tier", type=int, action="append", choices=[1, 2, 3])
    parser.add_argument("--all", action="store_true")
    parser.add_argument("--retry", action="store_true", help="re-plan talks whose last QA failed (once)")
    parser.add_argument("--record-run", nargs=4, metavar=("JOB_ID", "TOKENS", "TOOL_USES", "DURATION_MS"))
    parser.add_argument("--scope-name")
    parser.add_argument("--force", action="store_true", help="re-plan talks that already passed QA")
    parser.add_argument("--card-only", action="store_true", help="Tier 1 reformat: rewrite the card, keep questions and rubrics")
    args = parser.parse_args()
    conn = connect()
    if args.record_run:
        job_id, tokens, uses, ms = args.record_run
        row = conn.execute("SELECT agent FROM jobs WHERE job_id=?", (job_id,)).fetchone()
        with conn:
            conn.execute("INSERT INTO agent_runs(job_id,agent,total_tokens,tool_uses,duration_ms,recorded_at) VALUES (?,?,?,?,?,?)",
                         (job_id, row["agent"] if row else None, int(tokens), int(uses), int(ms), now_utc()))
        print("recorded")
        return 0
    if not (args.pilot or args.tier or args.all):
        parser.error("choose --pilot, --tier N or --all")

    clauses, params = [], []
    if args.pilot:
        clauses.append("t.pilot=1")
    if args.tier:
        clauses.append(f"t.tier IN ({','.join('?' * len(args.tier))})")
        params += args.tier
    where = ("WHERE " + " AND ".join(clauses)) if clauses else ""
    overrides_path = DATA / "schema_overrides.json"
    overrides = json.loads(overrides_path.read_text()) if overrides_path.exists() else {}
    scope = args.scope_name or ("pilot" if args.pilot else "t" + "".join(map(str, args.tier or [])) if args.tier else "all")

    rows = conn.execute(f"""SELECT t.talk_id FROM talks t {where} ORDER BY t.tier, t.priority_score DESC""", params).fetchall()
    singles: List[Dict[str, Any]] = []
    batchable: List[Dict[str, Any]] = []
    skipped: List[str] = []
    fallback: List[str] = []
    for row in rows:
        talk = dict(conn.execute("SELECT * FROM talks WHERE talk_id=?", (row["talk_id"],)).fetchone())
        rec = dict(conn.execute("SELECT * FROM recordings WHERE rec_id=?", (talk["primary_rec_id"],)).fetchone())
        ext = conn.execute("SELECT * FROM extractions WHERE talk_id=?", (talk["talk_id"],)).fetchone()
        stamp = now_utc()
        if rec["identity_status"] != "verified":
            with conn:
                conn.execute("INSERT OR REPLACE INTO extractions(talk_id,tier,status,attempts,updated_at) VALUES (?,?,?,?,?)",
                             (talk["talk_id"], talk["tier"], "skipped_needs_review", 0, stamp))
            skipped.append(f"{talk['talk_id']} needs_review")
            continue
        if rec["fetch_status"] != "ok":
            with conn:
                conn.execute("INSERT OR REPLACE INTO extractions(talk_id,tier,status,attempts,updated_at) VALUES (?,?,?,?,?)",
                             (talk["talk_id"], talk["tier"], "skipped_no_transcript", 0, stamp))
            skipped.append(f"{talk['talk_id']} no transcript ({rec['fetch_status']})")
            continue
        prior_errors: Optional[List[str]] = None
        attempts = 0
        if ext:
            attempts = ext["attempts"] or 0
            if ext["status"] == "qa_pass":
                if not args.force:
                    continue
                attempts = 0
            if ext["status"] == "qa_fail":
                if not args.retry:
                    continue
                if attempts >= 2:
                    fallback.append(talk["talk_id"])
                    continue
                last = conn.execute("SELECT errors FROM qa_results WHERE talk_id=? ORDER BY id DESC LIMIT 1", (talk["talk_id"],)).fetchone()
                prior_errors = json.loads(last["errors"]) if last else None
            elif ext["status"] in ("planned", "dispatched") and not args.retry:
                continue
        schema = classify_schema(talk, rec, overrides)
        agent = route_agent(talk, rec, schema)
        parts = split_parts(talk, rec)
        item = {"talk": talk, "rec": rec, "schema": schema, "agent": agent, "parts": parts,
                "prior_errors": prior_errors, "attempts": attempts}
        solo = talk["tier"] in (1, 2) or (rec["est_tokens"] or 0) > 60000
        (singles if solo else batchable).append(item)

    jobs: List[Dict[str, Any]] = []
    suffix = "_r1" if args.retry else ""
    for item in singles:
        talk = item["talk"]
        job_id = f"{scope}_{'deep' if item['agent'] == 'deep-extractor' else 'fast'}_{talk['talk_id']}{suffix}"
        if talk["tier"] == 3:
            prompt = build_batch_prompt(job_id, [item])
        else:
            if talk["tier"] == 1:
                prompt = build_card_prompt_t1(job_id, talk, item["rec"], item["schema"], item["agent"], item["parts"], item["prior_errors"], args.card_only)
            else:
                prompt = build_card_prompt(job_id, talk, item["rec"], item["schema"], item["agent"], item["parts"], item["prior_errors"])
        jobs.append({"job_id": job_id, "agent": item["agent"], "items": [item], "est_tokens": item["rec"]["est_tokens"] or 0, "prompt": prompt})
    batch: List[Dict[str, Any]] = []
    tokens = BATCH_OVERHEAD
    batches: List[List[Dict[str, Any]]] = []
    for item in sorted(batchable, key=lambda i: i["talk"]["talk_id"]):
        cost = (item["rec"]["est_tokens"] or 0) + OUTPUT_ALLOWANCE
        if batch and (len(batch) >= 12 or tokens + cost >= BATCH_LIMIT):
            batches.append(batch)
            batch, tokens = [], BATCH_OVERHEAD
        batch.append(item)
        tokens += cost
    if batch:
        batches.append(batch)
    for n, group in enumerate(batches, 1):
        job_id = f"{scope}_fast_batch{n:03d}{suffix}"
        est = BATCH_OVERHEAD + sum((i["rec"]["est_tokens"] or 0) + OUTPUT_ALLOWANCE for i in group)
        assert est < BATCH_LIMIT or len(group) == 1, f"{job_id} over budget"
        jobs.append({"job_id": job_id, "agent": "fast-extractor", "items": group, "est_tokens": est,
                     "prompt": build_batch_prompt(job_id, group)})

    stamp = now_utc()
    with conn:
        for job in jobs:
            atomic_write(DATA / "jobs" / f"{job['job_id']}.prompt.md", job["prompt"])
            meta = {"job_id": job["job_id"], "agent": job["agent"], "est_tokens": job["est_tokens"],
                    "talks": [i["talk"]["talk_id"] for i in job["items"]]}
            atomic_write(DATA / "jobs" / f"{job['job_id']}.json", json.dumps(meta, indent=2))
            conn.execute("INSERT OR REPLACE INTO jobs VALUES (?,?,?,?,?,?,?)",
                         (job["job_id"], "card" if job["items"][0]["talk"]["tier"] < 3 else "brief", job["agent"],
                          json.dumps(meta["talks"]), job["est_tokens"], "planned", stamp))
            for item in job["items"]:
                conn.execute("""INSERT OR REPLACE INTO extractions(talk_id,schema_type,tier,agent,model,job_id,status,attempts,qa_status,updated_at)
                                VALUES (?,?,?,?,?,?,?,?,?,?)""",
                             (item["talk"]["talk_id"], item["schema"], item["talk"]["tier"], job["agent"],
                              DEEP_MODEL if job["agent"] == "deep-extractor" else FAST_MODEL, job["job_id"], "planned",
                              item["attempts"] + 1, None, stamp))
    print(f"jobs planned: {len(jobs)}  skipped: {len(skipped)}  fallback-to-main-thread: {len(fallback)}")
    for job in jobs:
        names = ", ".join(f"{i['talk']['talk_id']}(T{i['talk']['tier']}/{i['schema']})" for i in job["items"])
        print(f"  {job['job_id']:44} {job['agent']:15} est_tokens={job['est_tokens']:>6}  {names}")
    for line in skipped:
        print("  skipped:", line)
    for talk_id in fallback:
        print("  FALLBACK (2 failed attempts, write in main thread):", talk_id)
    return 0


if __name__ == "__main__":
    sys.exit(main())
