# Job pilot_deep_10ecc183f1_r1: Tier 2 talk card (deep-extractor)

Talk: **Blockchains Are a Bad Idea (James Mickens)** (14:34, auto-en captions, visual flag low).
Task: read the transcript parts in order, then write one talk card, a questions file and a rubrics file.

## Previous attempt failed these deterministic checks. Fix all of them.
- rubric 10ecc183f1-q1: bad timestamp '08:49'
- rubric 10ecc183f1-q1: bad timestamp '09:35'
- rubric 10ecc183f1-q1: bad timestamp '11:07'
- rubric 10ecc183f1-q2: bad timestamp '05:45'
- rubric 10ecc183f1-q2: bad timestamp '06:32'
- rubric 10ecc183f1-q2: bad timestamp '10:21'
- rubric 10ecc183f1-q2: bad timestamp '11:07'
- rubric 10ecc183f1-q3: bad timestamp '10:21'
- rubric 10ecc183f1-q3: bad timestamp '11:07'
- rubric 10ecc183f1-q3: bad timestamp '12:39'

## Hard rules
1. Use only the transcript parts listed below. Do not use outside knowledge for any claim. If the talk does not support a section, write exactly: Not established by this source.
2. Timestamps: write `[MM:SS]` as in the transcript anchors, for example `[04:15]`, where MM is total minutes (a talk at 1 h 5 min is `[65:00]`). Use only anchors that appear in the transcript, or an anchor plus the seconds you can place from reading. Never exceed the talk duration.
3. Mark every statement as **Speaker Claim:** (the speaker said it) or **Extractor Note:** (your own link, inference or caveat). Every Speaker Claim paragraph or bullet that makes a technical claim must end with at least one `[MM:SS]`.
4. Preserve exact equations, data structures, real numbers, product names, historical bugs and dates the speaker gives.
5. Captions are auto-generated unless the Caption Type says manual. Names and jargon may be mis-transcribed. If a term looks wrong, quote it as heard and add an Extractor Note.
6. No placeholders: never write TODO, TBD, lorem, XX:XX, angle-bracket fillers, or a literal `[MM:SS]`.
7. Write files with the Write tool only, at the exact paths given. Write complete files in one call each. Do not create other files, except the working notes named below if any.
8. When done, reply with one line: the job id and the list of files written. A deterministic checker (`scripts/04_verify.py`) will read the files from disk; your reply is not accepted as proof.

## Transcript parts (read all, in order, with the Read tool)
1. `data/chunks/10ecc183f1_p01.txt`

## File 1: the talk card
Path: `kb/01_talks/10ecc183f1_blockchains-are-a-bad-idea-james-mickens.md`
Use this exact structure. Headings must match exactly. Copy every Provenance line character for character (Talk ID, URL, Duration, Caption Type, Visual Flag, Model ID, Schema, Tier). Do not reword values, for example Caption Type stays `auto-en`. Fill only Speaker.

```markdown
# Blockchains Are a Bad Idea (James Mickens)

## Provenance
- **Talk ID:** `10ecc183f1`
- **Speaker:** <speaker names from the title or transcript, or Not established by this source>
- **Verified URL:** https://www.youtube.com/watch?v=15RTC22Z2xI
- **Duration:** 14:34
- **Caption Type:** auto-en
- **Visual Flag:** low
- **Model ID:** claude-sonnet-5-5
- **Schema:** B
- **Tier:** 2

## Central Distinction Drawn
<analysis for this section>

## Axioms/Assumptions
<analysis for this section>

## Argument Chain (Premise -> Proof/Evidence -> Conclusion)
<analysis for this section>

## What Conventional Wisdom Misreads
<analysis for this section>

## Where the Model Breaks
<analysis for this section>

## Timestamped Evidence Ledger
| # | Timestamp | Claim | Verbatim snippet |
|---|-----------|-------|------------------|
| 1 | [04:15] | <one claim in your words> | "<6 to 25 consecutive words copied exactly from the transcript>" |

## Failure Modes & Boundary Conditions
<what breaks, when, and where the speaker says it stops applying, with [MM:SS]>
```

Schema B section guidance:
- **Central Distinction Drawn**: The one distinction the talk turns on, stated precisely.
- **Axioms/Assumptions**: Premises the argument takes as given, including unstated ones you can name.
- **Argument Chain (Premise -> Proof/Evidence -> Conclusion)**: Numbered chain. Each step: premise, the evidence or proof offered, the conclusion.
- **What Conventional Wisdom Misreads**: The common belief the talk attacks and the specific misreading.
- **Where the Model Breaks**: Cases the argument does not cover. Mark speaker admissions as Speaker Claim and your own as Extractor Note.

Requirements:
- At least 300 words of analysis outside the Provenance block and the ledger table.
- Evidence ledger: 5 to 10 rows. Each snippet is copied word for word from the transcript, contiguous, inside one paragraph (do not cross a `[MM:SS]` anchor). The timestamp is the nearest anchor at or before the snippet, at most 90 seconds before it.
- Distinguish **Speaker Claim:** from **Extractor Note:** throughout.

## File 2: questions
Path: `kb/retrieval/parts/10ecc183f1.questions.jsonl` (JSON Lines, one object per line, no blank lines)
Write exactly 3 questions. Questions are spoiler-free: they must not state or hint at the answer, and must not contain timestamps.
Fields: `q_id` (`10ecc183f1-q1`, `-q2`, ...), `talk_id` (`10ecc183f1`), `difficulty` (easy|medium|hard), `type` (recall|mechanism|boundary|diagnostic|contrast|applied), `prompt`.
Example line:
{"q_id": "10ecc183f1-q1", "talk_id": "10ecc183f1", "difficulty": "medium", "type": "mechanism", "prompt": "Why does the approach need X before Y, and what breaks if the order is swapped?"}

## File 3: rubrics
Path: `kb/retrieval/parts/10ecc183f1.rubrics.jsonl` (JSON Lines, one row per question, same `q_id`s)
Fields: `q_id`, `key_points` (list of at least 2 strings), `common_traps` (list of at least 1 string), `source_timestamps` (list of `[MM:SS]` strings, at least 1, each within the talk duration).
Every timestamp keeps its square brackets, as a JSON string: `"source_timestamps": ["[04:15]", "[12:40]"]`. A bare `04:15` fails the checker.
Example line:
{"q_id": "10ecc183f1-q1", "key_points": ["point one", "point two"], "common_traps": ["a typical wrong answer"], "source_timestamps": ["[04:15]", "[12:40]"]}
