# Resume prompt: HackerTube first-principles knowledge base

Paste everything below the line into a new Claude Code session opened in `/Users/harshk/Documents/Infra & Data`.

---

Resume the HackerTube knowledge-base build in `/Users/harshk/Documents/Infra & Data`. Work autonomously. Do not stop to ask for confirmation. Scope lock: Tier 1 only (45 talks). Tier 2 and Tier 3 stay paused.

## Rules

1. Run Python as `python3.12` with `export PATH="$PWD/.venv-hackertube/bin:$HOME/.local/bin:$PATH"`.
2. `data/pipeline.db` is the single source of truth. Do not rely on chat memory. Start with `python3.12 scripts/status.py`.
3. Python does ETL and verification. LLM agents only write cards. Never accept an agent's "done" reply. Run `python3.12 scripts/04_verify.py --jobs <ids>` after every batch.
4. Write files atomically (`tmp` then `os.replace`). Never run git write commands.
5. A video with identity score below 0.85 or no captions goes to `data/needs_review.csv` and the DB. Continue immediately.
6. Agents have only Read and Write tools. They cannot append, so each talk writes its own `kb/retrieval/parts/{talk_id}.*.jsonl` and `04_verify.py` rebuilds `kb/retrieval/questions.jsonl` and `rubrics.jsonl`.

## State at pause (verify with status.py, the DB wins)

- Done: Tier 1 fetch (44 of 45 talks have transcripts; 1 is `needs_review`: `70220df109`, Bryan Cantrill, Unix Philosophy to Big Data).
- Done: Tier 1 cards in the new perceptual format that passed `04_verify.py`. About 21 of 44 at pause. The rest are planned jobs named `t1_deep_<talk_id>` in `data/jobs/`.
- Done and working: `study.py` (review, drill, stats) and `app.py` (port 8765). Both were smoke-tested. They run on partial data. They have not been tested with pillar chapters or in a real browser.
- Not built: Phase 3 scripts and chapters, `04_verify.py --pillars`, `--synthesis`, `data/concept_graph.json`, `data/prereq_graph.json`, Phase 4 documents.

## Step 1: finish Tier 1 extraction

Loop until `status.py` shows 0 planned jobs:

1. `python3.12 scripts/status.py`. If a job shows "Dispatched but not passed" and its card file is missing, reset it:
   `UPDATE jobs SET status='planned' WHERE job_id=?` and `UPDATE extractions SET status='planned' WHERE job_id=? AND status='dispatched'`.
   If its card exists, just verify it.
2. `python3.12 scripts/wave.py 5 t1_` marks the next 5 planned jobs as dispatched and prints their ids.
3. Launch one `deep-extractor` subagent per id, all in one message. Prompt for each:
   `Project root: /Users/harshk/Documents/Infra & Data . Read /Users/harshk/Documents/Infra & Data/data/jobs/<job_id>.prompt.md and follow it exactly. All paths inside it are relative to the project root; prefix them with the root when calling Read or Write.`
4. As agents finish, run `python3.12 scripts/04_verify.py --jobs <ids>`. Refill the pool with `wave.py` so 5 stay in flight.
5. On failure: `python3.12 scripts/03_plan.py --tier 1 --retry --scope-name t1` creates `_r1` jobs with the checker errors injected. Dispatch once. After a second failure, fix the file directly in the main thread. Typical causes: Core Thesis over 60 words, bare `04:15` instead of `[04:15]` in rubric `source_timestamps`, wrong question counts.
6. Record agent tokens when known: `python3.12 scripts/03_plan.py --record-run <job_id> <tokens> <tool_uses> <duration_ms>`.

Measured cost: about 66k subagent tokens per deep card. Retry rate in the new format: about 1 in 20.

## Step 2: Phase 3, pillar chapters (not started)

1. Write `scripts/05_digest.py` that dumps a compact digest per Tier 1 card (title, speaker, thesis, regime, inversion table rows) to `data/work/tier1_digest.md`.
2. From the digest, define 8 to 10 pillars. Write `data/concept_graph.json` in this shape (study.py and app.py already read it):
   `{"pillars":[{"id":"01","slug":"...","title":"...","summary":"...","talks":[{"talk_id":"...","role":"core|supporting","why":"..."}]}]}`
   A talk may appear in several pillars. Every Tier 1 talk should be in at least one.
3. Write `data/prereq_graph.json`: `{"nodes":["01",...],"edges":[["01","03"],...]}`. An edge `[a,b]` means a is a prerequisite of b. It must be acyclic. Validate with a script.
4. Generate one prompt per pillar. Spawn `deep-extractor` agents, 4 at a time. Each reads its pillar's talk cards and writes `kb/02_pillars/{NN}_{slug}.md` with these H2 sections: Pillar System Map (Mermaid, quoted labels), Prerequisites & Learning Objectives, Bedrock Axioms & Progressive Mental Architecture (every claim linked as `[Talk title](../01_talks/{file}.md)` followed by `[MM:SS]`), Genuine Tensions, Regime Boundaries & Broken Binaries, Worked Example + Counterexample, Prediction & Applied Drills.
5. Drill format that `study.py` parses: in the chapter, each drill is its own paragraph starting `**D1 (prediction).** text`. In `kb/retrieval/pillar_keys/{NN}_key.md`, each drill is a `### D1` block with `**Key points:**` bullets, `**Common traps:**` bullets and `**Sources:**` text.
6. Add `04_verify.py --pillars`: chapters exist, required sections present, every `../01_talks/...` link resolves, every timestamp after a talk link is within that talk's duration, every drill has a key, the prereq graph is acyclic, every Tier 1 talk is linked.

## Step 3: Phase 4, synthesis (not started)

1. `kb/03_synthesis/PRINCIPLE_LIBRARY.md`: evidence-determined principles, no quota. Each needs at least 2 talks or 1 foundational proof, mechanism, story anchor, `[MM:SS]` citations, boundary condition, diagnostic question.
2. `kb/03_synthesis/CROSS_DOMAIN_HYPOTHESES.md`: structural parallels labeled Demonstrated or Hypothesis, with shared mechanism, differences, breakdown point, citations.
3. `kb/00_START_HERE.md`: topological reading order from `prereq_graph.json` (generate with a script), weekly active-recall cadence (include mentor, data and time external feedback checks), and a direct-watch list of talks with `Visual Dependency: high` (query the DB).

## Step 4: Phase 5, finish and report

1. Check JS syntax: extract the `<script>` block from `app.PAGE` and run it through macOS `osascript -l JavaScript` with `new Function(src)` (Node is not installed).
2. Start `python3.12 app.py`, curl `/api/index`, `/api/doc`, `/api/recall`, `/api/search`, `/api/graph`. Confirm path traversal and `kb/retrieval/` are blocked and grading without an answer is refused. Delete `data/mastery.db` after the test.
3. Print a morning report reconciled from `data/pipeline.db`: counts by status, pass rate, tokens from `agent_runs`, needs-review list, files created.
4. Give the user the command: `python3.12 app.py` then open `http://localhost:8765`, and `python3.12 study.py review --new 10` for Week 1.

## Where things are

- `scripts/01_parse.py` parse, dedupe, tier, pilot. `02_fetch.py` identity and captions. `03_plan.py` jobs and prompts (Tier 1 template is `card_template_t1`). `04_verify.py` QA gate. `spec.py` format constants. `wave.py` dispatch helper. `status.py` DB report. `common.py` helpers.
- Tier 1 card format: header line, `> **Core Thesis:**` (8 to 45 words), Mermaid Visual Map, inversion table (3 to 5 rows with `[MM:SS]`), Core Mechanics, Failure Modes, See the Matrix (exactly 3 questions), `<details>` ledger of 5 to 10 verbatim snippets. No "Speaker Claim" prefix. `> **Extractor Note:**` callouts only.
- The Mermaid check in `04_verify.py` is static (no parser offline). The app renders Mermaid from a CDN, so a diagram that passes can still fail to render. Spot check a few in the browser.
- Tier 2 and 3 pilot cards (Mickens, Moxie, BahnMining, Hickey) are in the old format. They are not shown in the app. Reformat them when Tier 2 resumes.
- Model IDs are not stored in the new card header. They are in `extractions.model` and are the prompt-supplied values (`claude-sonnet-5-5`, `claude-haiku-5-5`), not verified.

## Decisions made at pause (2026-11-27)

- Use the 21 finished cards now through `app.py` and `study.py`. Build pillars, graphs, synthesis and START_HERE only after all 44 Tier 1 cards pass, so the pillars are designed once.
- The user will read a few cards critically and give feedback. Apply it to `card_template_t1` in `scripts/03_plan.py` and patch the queued `data/jobs/t1_deep_*.prompt.md` files before dispatching the remaining 23.
- Model routing for Phases 3 and 4: add `.claude/agents/synthesizer.md` with `model: opus` (tools Read, Write) for pillar design, principle library, hypotheses and a semantic audit of 5 to 8 cards. Pillar chapters on Sonnet unless the first chapter reads thin. Card extraction stays on `deep-extractor` (Sonnet).
- Usage limits were weekly 71% and 5-hour 59% at pause. Remaining Tier 1 extraction is about 1.5M subagent tokens.


## Update at 5-hour limit pause (2026-11-28 early morning)

- Tier 1 cards passing QA: 36 of 44 extractable talks. Check `python3.12 scripts/status.py`.
- Still queued as planned jobs: t1_deep_f2aeb9e9c5, t1_deep_fc4a6d2d10, t1_deep_fd8e231c5f.
- Dispatched when the pause started (agents may or may not have finished writing): t1_deep_e2d918fc17, t1_deep_dc93eb83f7, t1_deep_e771c95e73, t1_deep_df397a54d7. For each, if its card file exists run `python3.12 scripts/04_verify.py --jobs <id>`. If the card is missing, reset it to planned (see Step 1) and re-dispatch.
- Blocked talk: `4fa52dcafc` (DEF CON 26 Christopher Domas, GOD MODE UNLOCKED). The agent's response was stopped by a safety classifier. It is logged in `data/blocked_talks.csv` with status `skipped_blocked`. Do not retry it or reword it automatically. The user decides. Pillar design must treat it as absent.
- Needs identity review: `70220df109` (Bryan Cantrill, Unix Philosophy to Big Data).
- New tooling already built and ready: `scripts/05_digest.py`, `scripts/06_pillars.py check|plan`, `scripts/07_start_here.py`, `04_verify.py --pillars` and `--synthesis`, `.claude/agents/synthesizer.md` (Opus). The static site builder is `python3.12 app.py --build-static site` (writes `site/`, ready for GitHub Pages; the user pushes it manually to a separate repo).
- Phase order from here: (1) finish extraction and verify; (2) `python3.12 scripts/05_digest.py`; (3) one `synthesizer` (Opus) call reads `data/work/tier1_digest.md` and writes `data/concept_graph.json` and `data/prereq_graph.json`, then `python3.12 scripts/06_pillars.py check`; (4) `python3.12 scripts/06_pillars.py plan`, then dispatch `pillar_NN` jobs (prompts in `data/jobs/pillar_NN.prompt.md`) to `deep-extractor` (Sonnet), 4 at a time, then `python3.12 scripts/04_verify.py --pillars`; (5) two `synthesizer` calls write `kb/03_synthesis/PRINCIPLE_LIBRARY.md` (blocks `### P1. Title` with bold labels Statement, Mechanism, Evidence, Story anchor, Boundary condition, Diagnostic question) and `kb/03_synthesis/CROSS_DOMAIN_HYPOTHESES.md` (blocks `### H1. Title` with labels Label (Demonstrated or Hypothesis), Shared mechanism, Critical differences, Breakdown point, Citations); (6) `python3.12 scripts/07_start_here.py`, then `python3.12 scripts/04_verify.py --synthesis`; (7) rebuild the site with `--build-static site`, JS syntax check, server smoke test, morning report.
- Cost notes: keep 5 card agents in flight with a rolling pool, verify in batches, give agents only the files they need, and use Opus only for pillar design, the principle library and the hypotheses. Do not spawn extra audit agents unless the user asks.

## Completion update (2026-11-28)

Tier 1 build is complete: 43 of 43 extractable cards, 10 pillar chapters with answer keys, principle library (16), cross-domain hypotheses (10), START_HERE, `study.py`, `app.py` and the static site in `site/` all pass their checks (`04_verify.py`, `--pillars`, `--synthesis`).
Open items: talk `4fa52dcafc` (blocked by a safety stop, needs a human decision), talk `70220df109` (identity needs manual review), Tier 2 and Tier 3 still paused, Tier 2 and 3 pilot cards are in the old format.
Rebuild the site after any change with `python3.12 app.py --build-static site`.
