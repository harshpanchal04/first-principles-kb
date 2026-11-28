# Job reformat_deep_962bfd0385: Tier 1 perceptual talk card (deep-extractor) [card only]

Talk: **The Simple Essence of Automatic Differentiation - Conal Elliott** (1:30:45, manual-en captions, visual dependency low, schema B).
Goal: build first-principles visual intuition. Clean prose, no walls of labels. Read the transcript parts in order, then write the files below.

## Reformat job
An older card for this talk exists at `kb/01_talks/962bfd0385_the-simple-essence-of-automatic-differentiation-conal-elliot.md` in a previous format. Read it first, keep its verified facts, and rewrite it in the new structure below. Re-check every timestamp and snippet against the transcript. Do not copy any 'Speaker Claim' prefix.
The questions and rubrics already exist and pass QA. Do NOT touch them. Write only the card.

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
1. `data/chunks/962bfd0385_p01.txt`
2. `data/chunks/962bfd0385_p02.txt`
3. `data/chunks/962bfd0385_p03.txt`

## File 1: the talk card
Path: `kb/01_talks/962bfd0385_the-simple-essence-of-automatic-differentiation-conal-elliot.md`
Use this exact structure and these exact headings. Copy Duration, URL, Captions, Visual Dependency and Schema character for character. Fill Speaker and System Regime (Cynefin: Clear, Complicated, Complex, Chaotic, or Multi-regime if the talk spans several).

```markdown
# The Simple Essence of Automatic Differentiation - Conal Elliott
**Speaker:** <speaker names from the title or transcript, or Not established by this source> | **Duration:** 1:30:45 | **URL:** https://www.youtube.com/watch?v=ne99laPUxN4 | **Captions:** manual-en | **Visual Dependency:** low | **Schema:** B | **System Regime:** <exactly one of: Clear, Complicated, Complex, Chaotic, Multi-regime>

> **Core Thesis:** <one razor-sharp sentence stating the central claim>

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

Schema B guidance: Conceptual or theory talk. In Core Mechanics give the argument chain as numbered bullets: premise, the evidence or proof offered, conclusion. Name the central distinction and the axioms. In Failure Modes say where the model breaks.

Requirements:
- Visual Map: a valid Mermaid diagram (flowchart, sequenceDiagram or stateDiagram-v2) of the talk's causal loop, system architecture, or before-versus-after shift, strictly derived from the transcript. At least 3 edges, at most 14 nodes. Every flowchart node label and edge label is in double quotes. No parentheses, quotes, colons or semicolons inside labels.
- Inversion table: 3 to 5 rows. Each anchor cell names a specific story, bug, number or experiment and ends with `[MM:SS]`.
- Core Mechanics and Failure Modes: bullets with a bold lead-in; each bullet ends with `[MM:SS]`.
- See the Matrix: exactly 3 numbered questions, each ending with `?`, each a real-world check a practitioner runs on a codebase, system or organization to spot this pattern.
- At least 450 words outside the header line, the Mermaid block and the ledger (aim for 900 to 1600).
- Ledger: 5 to 10 rows inside the `<details>` block. Each snippet is copied word for word from the transcript, contiguous, inside one paragraph (do not cross a `[MM:SS]` anchor). The time is the nearest anchor at or before the snippet, at most 90 seconds before it.
