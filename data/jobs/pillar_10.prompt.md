# Job pillar_10: write pillar chapter "Software over time: compatibility, intent and evolvability"

Pillar summary: Reason about why long-lived software values compatibility and evolvability over local improvement, and how intent is lost or kept across generations of maintainers.
Prerequisite pillars: [Simplicity as fewer interactions: coupling and composition](05_simplicity-coupling-and-composition.md)
Pillars that build on this one: none

You write a textbook chapter that builds first-principles understanding across several talks. The talk cards are already evidence-checked. Read every card listed below with the Read tool, in full. Use only what the cards say. Where you connect or infer beyond a card, mark it `> **Synthesis Note:** ...`.

## Talk cards (read all)
- [core] `kb/01_talks/78d2514fad_brian-goetz-stewardship-the-sobering-parts.md` | link as `[Brian Goetz - Stewardship: the Sobering Parts](../01_talks/78d2514fad_brian-goetz-stewardship-the-sobering-parts.md)` | duration 1:03:31 | why in this pillar: Treats compatibility as the platform's asset, so with millions of users no change is minor and doing nothing can be correct.
- [core] `kb/01_talks/e771c95e73_monktoberfest-2016-bryan-cantrill-oral-tradition-in-software.md` | link as `[Monktoberfest 2016: Bryan Cantrill - Oral Tradition in Software Engineering](../01_talks/e771c95e73_monktoberfest-2016-bryan-cantrill-oral-tradition-in-software.md)` | duration 48:00 | why in this pillar: Argues code outlives its authors and intent must be passed on as narrative.
- [core] `kb/01_talks/84a34b456f_we-really-don-t-know-how-to-compute-gerald-sussman-2011.md` | link as `["We Really Don't Know How to Compute!" - Gerald Sussman (2011)](../01_talks/84a34b456f_we-really-don-t-know-how-to-compute-gerald-sussman-2011.md)` | duration 1:04:19 | why in this pillar: Names evolvability, not correctness, as the real problem for computer engineers.
- [core] `kb/01_talks/13e23c7caf_joe-armstrong-keynote-the-forgotten-ideas-in-computer-scienc.md` | link as `[Joe Armstrong - Keynote: The Forgotten Ideas in Computer Science - Code BEAM SF 2018](../01_talks/13e23c7caf_joe-armstrong-keynote-the-forgotten-ideas-in-computer-scienc.md)` | duration 49:36 | why in this pillar: Shows important ideas were buried under bloat and lock-in, and one-way links break when pages move.
- [supporting] `kb/01_talks/e2d918fc17_cppcon-2016-chandler-carruth-garbage-in-garbage-out-arguing.md` | link as `[CppCon 2016: Chandler Carruth “Garbage In, Garbage Out: Arguing about Undefined Behavior..."](../01_talks/e2d918fc17_cppcon-2016-chandler-carruth-garbage-in-garbage-out-arguing.md)` | duration 57:39 | why in this pillar: Requires a new contract to be compatible with existing code and shows violations stay latent until infrastructure changes.
- [supporting] `kb/01_talks/0e9de94b69_computer-science-a-guide-for-the-perplexed-joe-armstrong-got.md` | link as `[Computer Science - A Guide for the Perplexed • Joe Armstrong • GOTO 2018](../01_talks/0e9de94b69_computer-science-a-guide-for-the-perplexed-joe-armstrong-got.md)` | duration 1:02:28 | why in this pillar: Argues version numbers cannot guarantee compatibility and users reject changes they must relearn.

## Hard rules
1. Every major claim links to its talk card and carries a timestamp: `[Talk title](../01_talks/<file>.md) [MM:SS]`, link first, then the timestamp, using timestamps that appear in that card (ledger, mechanics or tables). Never exceed that talk's duration.
2. No outside facts. Write exactly "Not established by these sources" when the cards do not support something.
3. No placeholders, no TODO, no literal `[MM:SS]`.
4. Write files with the Write tool only, at the exact paths below, each in one call. Reply with one line naming the files written. A script (`04_verify.py --pillars`) checks the files on disk.

## File 1: `kb/02_pillars/10_software-over-time.md`
Start with `# 10 Software over time: compatibility, intent and evolvability`, then these H2 sections with exactly these headings:
1. `## Pillar System Map`: one Mermaid flowchart (```mermaid) of the pillar's causal structure, at least 4 edges and at most 14 nodes. Every node label and edge label in double quotes, no parentheses, quotes, colons or semicolons inside labels. One sentence below it saying how to read it.
2. `## Prerequisites & Learning Objectives`: which prerequisite pillars to finish first (use the links given above), then 4 to 6 learning objectives as "After this chapter you can ..." bullets.
3. `## Bedrock Axioms & Progressive Mental Architecture`: 4 to 6 numbered axioms, each stated precisely, then built up in order so each rests on the previous. Cite talks as in rule 1. Include at least 10 cited claims in the chapter overall, covering every core talk at least once.
4. `## Genuine Tensions, Regime Boundaries & Broken Binaries`: real disagreements between talks (who says what, with citations), the exact boundary conditions where each approach wins or fails (name the system regime: Clear, Complicated, Complex or Chaotic when the cards support it), and false trade-offs that a better design removes (mark your own reasoning as a Synthesis Note).
5. `## Worked Example + Counterexample`: one concrete worked example that applies several axioms step by step, then a counterexample where the same reasoning fails and why. Cite the cards for facts.
6. `## Prediction & Applied Drills`: 5 to 7 drills, each its own paragraph starting exactly `**D1 (prediction).**` or `**D2 (applied).**` and so on in order. Prediction drills ask what will happen before the learner knows. Applied drills ask the learner to inspect or redesign a real system. Drills never contain the answer.

At least 900 words of analysis. Clear prose, bold lead-ins where they help, no filler.

## File 2: `kb/retrieval/pillar_keys/10_key.md`
Answer keys, one block per drill, exactly this shape:

### D1
**Key points:**
- point one
- point two
**Common traps:**
- a typical wrong answer
**Sources:** `[Talk title](../01_talks/<file>.md) [MM:SS]` links that back the key points

Each block has at least 2 key points, at least 1 trap, and at least one linked source with a timestamp.
