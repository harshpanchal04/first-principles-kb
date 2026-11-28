# Job pilot_deep_c5b0990088_r1: Tier 1 talk card (deep-extractor)

Talk: **Bret Victor - Inventing on Principle** (54:20, auto-en captions, visual flag high).
Task: read the transcript parts in order, then write one talk card, a questions file and a rubrics file.

## Previous attempt failed these deterministic checks. Fix all of them.
- rubric c5b0990088-q1: bad timestamp '01:43'
- rubric c5b0990088-q1: bad timestamp '22:49'
- rubric c5b0990088-q2: bad timestamp '11:52'
- rubric c5b0990088-q2: bad timestamp '12:39'
- rubric c5b0990088-q2: bad timestamp '13:26'
- rubric c5b0990088-q3: bad timestamp '21:07'
- rubric c5b0990088-q3: bad timestamp '21:53'
- rubric c5b0990088-q4: bad timestamp '23:36'
- rubric c5b0990088-q4: bad timestamp '26:39'
- rubric c5b0990088-q4: bad timestamp '27:25'
- rubric c5b0990088-q5: bad timestamp '51:38'
- rubric c5b0990088-q5: bad timestamp '52:24'
- rubric c5b0990088-q6: bad timestamp '42:20'
- rubric c5b0990088-q6: bad timestamp '43:06'
- rubric c5b0990088-q6: bad timestamp '43:53'
- rubric c5b0990088-q7: bad timestamp '17:18'
- rubric c5b0990088-q7: bad timestamp '25:54'
- rubric c5b0990088-q7: bad timestamp '51:38'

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
1. `data/chunks/c5b0990088_p01.txt`
2. `data/chunks/c5b0990088_p02.txt`

## File 1: the talk card
Path: `kb/01_talks/c5b0990088_bret-victor-inventing-on-principle.md`
Use this exact structure. Headings must match exactly. Copy every Provenance line character for character (Talk ID, URL, Duration, Caption Type, Visual Flag, Model ID, Schema, Tier). Do not reword values, for example Caption Type stays `auto-en`. Fill only Speaker.

```markdown
# Bret Victor - Inventing on Principle

## Provenance
- **Talk ID:** `c5b0990088`
- **Speaker:** <speaker names from the title or transcript, or Not established by this source>
- **Verified URL:** https://www.youtube.com/watch?v=EGqwXt90ZqA
- **Duration:** 54:20
- **Caption Type:** auto-en
- **Visual Flag:** high
- **Model ID:** claude-sonnet-5-5
- **Schema:** C
- **Tier:** 1

## What Happens On Screen
<analysis for this section>

## Claim Demonstrated
<analysis for this section>

## Visual Gaps Requiring Direct Viewing
<analysis for this section>

## Transferable Design Principle
<analysis for this section>

## Timestamped Evidence Ledger
| # | Timestamp | Claim | Verbatim snippet |
|---|-----------|-------|------------------|
| 1 | [04:15] | <one claim in your words> | "<6 to 25 consecutive words copied exactly from the transcript>" |

## Failure Modes & Boundary Conditions
<what breaks, when, and where the speaker says it stops applying, with [MM:SS]>
```

Schema C section guidance:
- **What Happens On Screen**: From transcript cues only (what the speaker says they show, type, drag, click). Do not invent visuals.
- **Claim Demonstrated**: The claim the demo is meant to prove and how the demo supports it.
- **Visual Gaps Requiring Direct Viewing**: Timestamped spots where the transcript alone cannot convey the point. Each needs a [MM:SS] anchor.
- **Transferable Design Principle**: The principle that transfers to other work, with its boundary.

Requirements:
- At least 450 words of analysis outside the Provenance block and the ledger table.
- Evidence ledger: 5 to 10 rows. Each snippet is copied word for word from the transcript, contiguous, inside one paragraph (do not cross a `[MM:SS]` anchor). The timestamp is the nearest anchor at or before the snippet, at most 90 seconds before it.
- Distinguish **Speaker Claim:** from **Extractor Note:** throughout.

## File 2: questions
Path: `kb/retrieval/parts/c5b0990088.questions.jsonl` (JSON Lines, one object per line, no blank lines)
Write 5 to 7 questions plus 1 applied design challenge (type `applied`). Questions are spoiler-free: they must not state or hint at the answer, and must not contain timestamps.
Fields: `q_id` (`c5b0990088-q1`, `-q2`, ...), `talk_id` (`c5b0990088`), `difficulty` (easy|medium|hard), `type` (recall|mechanism|boundary|diagnostic|contrast|applied), `prompt`.
Example line:
{"q_id": "c5b0990088-q1", "talk_id": "c5b0990088", "difficulty": "medium", "type": "mechanism", "prompt": "Why does the approach need X before Y, and what breaks if the order is swapped?"}

## File 3: rubrics
Path: `kb/retrieval/parts/c5b0990088.rubrics.jsonl` (JSON Lines, one row per question, same `q_id`s)
Fields: `q_id`, `key_points` (list of at least 2 strings), `common_traps` (list of at least 1 string), `source_timestamps` (list of `[MM:SS]` strings, at least 1, each within the talk duration).
Every timestamp keeps its square brackets, as a JSON string: `"source_timestamps": ["[04:15]", "[12:40]"]`. A bare `04:15` fails the checker.
Example line:
{"q_id": "c5b0990088-q1", "key_points": ["point one", "point two"], "common_traps": ["a typical wrong answer"], "source_timestamps": ["[04:15]", "[12:40]"]}
