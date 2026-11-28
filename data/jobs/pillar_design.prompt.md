# Job pillar_design: design the knowledge pillars (many-to-many) and the prerequisite graph

Project root: /Users/harshk/Documents/Infra & Data

Read `data/work/tier1_digest.md` (one entry per talk: id, title, speaker, schema, regime, visual flag, thesis, and the conventional-assumption inversions). It covers every passing Tier 1 card. You may open a full card at `kb/01_talks/<talk_id>_*.md` only when the digest is not enough to place a talk. Do not read transcripts.

## Task
Group the talks into 8 to 10 knowledge pillars that teach first-principles thinking across domains. A pillar is a coherent body of understanding (a set of axioms that explain why things behave as they do), not a topic bucket or a language/tool label. Good pillars cut across technologies, for example around feedback and failure in complex systems, state and consistency, how abstraction and representation shape thought, and how incentives and institutions shape outcomes. Choose the pillars from what the talks actually say. Do not force a list.

Rules:
1. Many-to-many: a talk may sit in 1 to 3 pillars when it genuinely supports each. Every talk in the digest must be in at least one pillar. A talk is `core` in the pillar it most defines (and at most one or two others) and `supporting` elsewhere. Each pillar has at least 3 talks and at least 2 core talks, and at most about 12 talks.
2. Each pillar has: `id` ("01" to "NN", two digits), `slug` (kebab-case, at most 5 words), `title` (clear, specific, not a single technology name), `summary` (one sentence, what a learner will be able to reason about), and `talks`: a list of `{"talk_id": "...", "role": "core" or "supporting", "why": "one short sentence on what this talk contributes to the pillar"}`.
3. Prerequisite graph: an edge `[a, b]` means pillar a must be understood before pillar b. It must be acyclic and meaningful (b actually builds on a), with no trivial chain just to link everything. A pillar may have 0 to 3 prerequisites. At least 2 pillars have no prerequisite.
4. Use only the exact `talk_id` values from the digest. Do not include talks that are not in the digest.

## Output (write both files with the Write tool, each in one call)
`data/concept_graph.json`:
{"pillars": [{"id": "01", "slug": "...", "title": "...", "summary": "...", "talks": [{"talk_id": "...", "role": "core", "why": "..."}]}]}

`data/prereq_graph.json`:
{"nodes": ["01", "02"], "edges": [["01", "02"]]}

Valid JSON only. When done, reply with one line: pillar count, number of multi-pillar talks, number of edges. A script (`06_pillars.py check`) validates both files from disk.
