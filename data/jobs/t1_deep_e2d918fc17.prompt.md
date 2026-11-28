# Job t1_deep_e2d918fc17: Tier 1 perceptual talk card (deep-extractor)

Talk: **CppCon 2016: Chandler Carruth “Garbage In, Garbage Out: Arguing about Undefined Behavior..."** (57:39, auto-en captions, visual dependency low, schema A).
Goal: build first-principles visual intuition. Clean prose, no walls of labels. Read the transcript parts in order, then write the files below.

## Hard rules
1. Use only the transcript parts listed below. Do not use outside knowledge for any claim. If the talk does not support a part, write exactly: Not established by this source.
2. Timestamps: write `[MM:SS]` as in the transcript anchors, for example `[04:15]`, where MM is total minutes (a talk at 1 h 5 min is `[65:00]`). Never exceed the talk duration.
3. A direct statement that ends with `[MM:SS]` is the speaker's claim. Do NOT write the words "Speaker Claim". Use a blockquote callout `> **Extractor Note:** ...` only to flag an inference you made, slide or visual content the transcript does not give, or a garbled auto-caption term. The text "Extractor Note" must never appear outside that exact callout form.
4. Preserve exact equations, data structures, real numbers, product names, historical incidents and dates the speaker gives.
5. Captions are auto-generated unless the Captions field says manual. Names and jargon may be mis-transcribed. Quote a doubtful term as heard and flag it in an Extractor Note.
6. No placeholders: never write TODO, TBD, lorem, XX:XX, angle-bracket fillers, or a literal `[MM:SS]`.
7. Write files with the Write tool only, at the exact paths given. Write each file completely in one call. Do not create other files, except the working notes named below if any.
8. When done, reply with one line: the job id and the files written. A deterministic checker (`scripts/04_verify.py`) reads the files from disk; your reply is not accepted as proof.

## Transcript parts (read all, in order, with the Read tool)
1. `data/chunks/e2d918fc17_p01.txt`
2. `data/chunks/e2d918fc17_p02.txt`

## File 1: the talk card
Path: `kb/01_talks/e2d918fc17_cppcon-2016-chandler-carruth-garbage-in-garbage-out-arguing.md`
Use this exact structure and these exact headings. Copy Duration, URL, Captions, Visual Dependency and Schema character for character. Fill Speaker and System Regime (Cynefin: Clear, Complicated, Complex, Chaotic, or Multi-regime if the talk spans several).

```markdown
# CppCon 2016: Chandler Carruth “Garbage In, Garbage Out: Arguing about Undefined Behavior..."
**Speaker:** <speaker names from the title or transcript, or Not established by this source> | **Duration:** 57:39 | **URL:** https://www.youtube.com/watch?v=yG1OZ69H_-o | **Captions:** auto-en | **Visual Dependency:** low | **Schema:** A | **System Regime:** <exactly one of: Clear, Complicated, Complex, Chaotic, Multi-regime>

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
```

Schema A guidance: Mechanism talk. In Core Mechanics give the exact mechanism step by step (data structures, algorithms, message flow, numbers). In Failure Modes give the specific orderings or conditions that break it.

Requirements:
- Visual Map: a valid Mermaid diagram (flowchart, sequenceDiagram or stateDiagram-v2) of the talk's causal loop, system architecture, or before-versus-after shift, strictly derived from the transcript. At least 3 edges, at most 14 nodes. Every flowchart node label and edge label is in double quotes. No parentheses, quotes, colons or semicolons inside labels.
- Inversion table: 3 to 5 rows. Each anchor cell names a specific story, bug, number or experiment and ends with `[MM:SS]`.
- Core Mechanics and Failure Modes: bullets with a bold lead-in; each bullet ends with `[MM:SS]`.
- See the Matrix: exactly 3 numbered questions, each ending with `?`, each a real-world check a practitioner runs on a codebase, system or organization to spot this pattern.
- At least 450 words outside the header line, the Mermaid block and the ledger (aim for 900 to 1600).
- Ledger: 5 to 10 rows inside the `<details>` block. Each snippet is copied word for word from the transcript, contiguous, inside one paragraph (do not cross a `[MM:SS]` anchor). The time is the nearest anchor at or before the snippet, at most 90 seconds before it.

## File 2: questions
Path: `kb/retrieval/parts/e2d918fc17.questions.jsonl` (JSON Lines, one object per line, no blank lines)
Write 5 to 7 atomic recall or prediction questions plus 1 applied design challenge (type `applied`). Questions are spoiler-free: they must not state or hint at the answer and must not contain timestamps.
Fields: `q_id` (`e2d918fc17-q1`, `-q2`, ...), `talk_id` (`e2d918fc17`), `difficulty` (easy|medium|hard), `type` (recall|mechanism|boundary|diagnostic|contrast|applied), `prompt`.
Example line:
{"q_id": "e2d918fc17-q1", "talk_id": "e2d918fc17", "difficulty": "medium", "type": "mechanism", "prompt": "Why does the approach need X before Y, and what breaks if the order is swapped?"}

## File 3: rubrics
Path: `kb/retrieval/parts/e2d918fc17.rubrics.jsonl` (JSON Lines, one row per question, same `q_id`s)
Fields: `q_id`, `key_points` (list of at least 2 strings), `common_traps` (list of at least 1 string), `source_timestamps` (list of at least 1 string, each within the talk duration).
Every timestamp keeps its square brackets as a JSON string: `"source_timestamps": ["[04:15]", "[12:40]"]`. A bare `04:15` fails the checker.
Example line:
{"q_id": "e2d918fc17-q1", "key_points": ["point one", "point two"], "common_traps": ["a typical wrong answer"], "source_timestamps": ["[04:15]", "[12:40]"]}
