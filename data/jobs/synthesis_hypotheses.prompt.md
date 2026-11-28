# Job synthesis_hypotheses: write the Cross-Domain Hypotheses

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
Write `kb/03_synthesis/CROSS_DOMAIN_HYPOTHESES.md`: structural parallels between distant domains that the talks touch (for example computing, biology, institutions, physical systems, organizations). 6 to 10 hypotheses. Each pairs two or more domains and names the shared mechanism, never just an analogy in vocabulary.

Labeling is strict. Use `Demonstrated` only when the cited talks themselves show the same mechanism in both domains. Use `Hypothesis` when you are connecting domains the talks keep separate; then say what evidence would test it.

Start with `# Cross-Domain Hypotheses`, then a short paragraph explaining the two labels. Then one block per hypothesis, exactly this shape:

### H1. Short title naming the parallel
**Label:** Demonstrated or Hypothesis (exactly one of these two words)
**Shared mechanism:** the common structure, stated precisely.
**Critical differences:** what differs between the domains and why it matters.
**Breakdown point:** the condition where the parallel stops holding.
**Citations:** at least two cited talks (link then timestamp), covering the domains involved.

Number H1, H2, ... in order. Every label must appear in every block.
