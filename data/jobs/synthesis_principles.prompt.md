# Job synthesis_principles: write the Principle Library

Project root: /Users/harshk/Documents/Infra & Data

## Inputs (read with the Read tool)
1. `data/work/tier1_digest.md`: one entry per talk (id, title, thesis, inversions).
2. All pillar chapters in `kb/02_pillars/` (10 files, `01_*.md` to `10_*.md`). They already link talks with verified `[Talk](../01_talks/<file>.md) [MM:SS]` citations.
3. Talk cards in `kb/01_talks/<talk_id>_*.md` only when you need a precise timestamp or fact the chapters do not give.

## Evidence rules (a script checks these from disk)
- Cite as `[Talk title](../01_talks/<file>.md) [MM:SS]`: the link first, then the timestamp. Use only (link, timestamp) pairs that appear in the pillar chapters or in that talk's card. The timestamp must literally appear in that card. Never exceed the talk's duration.
- Use only what the cards and chapters support. Mark your own inference as `Inference:` inside the text. No outside facts, no invented numbers, no filler.
- No placeholders, no TODO, no literal `[MM:SS]`.
- Write the file with the Write tool in one call. Reply with one line: file written and block count.

## Task
Write `kb/03_synthesis/PRINCIPLE_LIBRARY.md`: the universal principles the evidence supports across the pillars. There is no quota. Include a principle only if at least 2 independent talks support it (cited), or one talk gives a foundational proof or mechanism (then write the words `Foundational proof` in the Evidence line). Prefer 10 to 16 strong principles over a long list. Merge near-duplicates. Order them from most foundational to most applied.

Start with `# Principle Library`, then a short paragraph on how to use it. Then one block per principle, exactly this shape (bold labels, one line or short paragraph each):

### P1. Short principle title
**Statement:** one precise sentence.
**Mechanism:** why it is true, step by step, from first principles.
**Evidence:** at least two cited talks with what each shows (link then timestamp, as above).
**Story anchor:** one vivid concrete story, incident or number from a talk that makes it memorable (cited).
**Boundary condition:** where the principle stops applying or flips, ideally stated by a talk (cited), otherwise marked `Inference:`.
**Diagnostic question:** one question a practitioner asks about a real system to spot this principle at work. It must end with a question mark.

Number principles P1, P2, ... in order. Every label must appear in every block.
