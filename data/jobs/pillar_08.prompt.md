# Job pillar_08: write pillar chapter "Physical limits, scaling laws and growth curves"

Pillar summary: Reason about how exponents, energy density, cascading S-curves and hardware cost set what growth and speedup are possible.
Prerequisite pillars: none (this is a starting pillar)
Pillars that build on this one: none

You write a textbook chapter that builds first-principles understanding across several talks. The talk cards are already evidence-checked. Read every card listed below with the Read tool, in full. Use only what the cards say. Where you connect or infer beyond a card, mark it `> **Synthesis Note:** ...`.

## Talk cards (read all)
- [core] `kb/01_talks/042978b843_vaclav-smil-at-driva-climate-investment-meeting-2019.md` | link as `[Václav Smil at Driva Climate Investment Meeting 2019](../01_talks/042978b843_vaclav-smil-at-driva-climate-investment-meeting-2019.md)` | duration 52:11 | why in this pillar: Shows fossil share barely moved and that energy, unlike electronics, improves at 1.5 to 3 percent a year.
- [core] `kb/01_talks/0cd6d23b58_geoffrey-west-on-complexity.md` | link as `[Geoffrey West on COMPLEXITY](../01_talks/0cd6d23b58_geoffrey-west-on-complexity.md)` | duration 40:51 | why in this pillar: Shows sublinear and superlinear scaling exponents decide between leveling off and a finite time singularity.
- [core] `kb/01_talks/15fc271324_jim-keller-moores-law-is-not-dead.md` | link as `[Jim Keller: Moore’s Law is Not Dead](../01_talks/15fc271324_jim-keller-moores-law-is-not-dead.md)` | duration 1:04:53 | why in this pillar: Shows Moore's Law as a cascade of diminishing-return curves, each limit replaced by a different innovation.
- [supporting] `kb/01_talks/0e9de94b69_computer-science-a-guide-for-the-perplexed-joe-armstrong-got.md` | link as `[Computer Science - A Guide for the Perplexed • Joe Armstrong • GOTO 2018](../01_talks/0e9de94b69_computer-science-a-guide-for-the-perplexed-joe-armstrong-got.md)` | duration 1:02:28 | why in this pillar: Compares algorithm and language speedups with the larger gain from waiting for hardware.
- [supporting] `kb/01_talks/13e23c7caf_joe-armstrong-keynote-the-forgotten-ideas-in-computer-scienc.md` | link as `[Joe Armstrong - Keynote: The Forgotten Ideas in Computer Science - Code BEAM SF 2018](../01_talks/13e23c7caf_joe-armstrong-keynote-the-forgotten-ideas-in-computer-scienc.md)` | duration 49:36 | why in this pillar: Argues hardware does most of the speedup, so tuning code is often the wrong lever.
- [supporting] `kb/01_talks/34e720c7f6_ryan-dahl-history-of-node-js.md` | link as `[Ryan Dahl - History of Node.js](../01_talks/34e720c7f6_ryan-dahl-history-of-node-js.md)` | duration 1:03:41 | why in this pillar: Compares tens of megabytes per process with about one kilobyte per connection.
- [supporting] `kb/01_talks/dbc4c7e521_autonomous-testing-and-the-future-of-software-development-wi.md` | link as `[Autonomous Testing and the Future of Software Development - Will Wilson](../01_talks/dbc4c7e521_autonomous-testing-and-the-future-of-software-development-wi.md)` | duration 32:02 | why in this pillar: Argues exponential growth signals an early technology, not a special one.
- [supporting] `kb/01_talks/7d767c7a79_oral-history-of-donald-knuth-part-1.md` | link as `[Oral History of Donald Knuth Part 1](../01_talks/7d767c7a79_oral-history-of-donald-knuth-part-1.md)` | duration 3:07:26 | why in this pillar: Shows one good combinatorial idea can remove six orders of magnitude of cost.

## Hard rules
1. Every major claim links to its talk card and carries a timestamp: `[Talk title](../01_talks/<file>.md) [MM:SS]`, link first, then the timestamp, using timestamps that appear in that card (ledger, mechanics or tables). Never exceed that talk's duration.
2. No outside facts. Write exactly "Not established by these sources" when the cards do not support something.
3. No placeholders, no TODO, no literal `[MM:SS]`.
4. Write files with the Write tool only, at the exact paths below, each in one call. Reply with one line naming the files written. A script (`04_verify.py --pillars`) checks the files on disk.

## File 1: `kb/02_pillars/08_physical-limits-and-scaling-laws.md`
Start with `# 08 Physical limits, scaling laws and growth curves`, then these H2 sections with exactly these headings:
1. `## Pillar System Map`: one Mermaid flowchart (```mermaid) of the pillar's causal structure, at least 4 edges and at most 14 nodes. Every node label and edge label in double quotes, no parentheses, quotes, colons or semicolons inside labels. One sentence below it saying how to read it.
2. `## Prerequisites & Learning Objectives`: which prerequisite pillars to finish first (use the links given above), then 4 to 6 learning objectives as "After this chapter you can ..." bullets.
3. `## Bedrock Axioms & Progressive Mental Architecture`: 4 to 6 numbered axioms, each stated precisely, then built up in order so each rests on the previous. Cite talks as in rule 1. Include at least 10 cited claims in the chapter overall, covering every core talk at least once.
4. `## Genuine Tensions, Regime Boundaries & Broken Binaries`: real disagreements between talks (who says what, with citations), the exact boundary conditions where each approach wins or fails (name the system regime: Clear, Complicated, Complex or Chaotic when the cards support it), and false trade-offs that a better design removes (mark your own reasoning as a Synthesis Note).
5. `## Worked Example + Counterexample`: one concrete worked example that applies several axioms step by step, then a counterexample where the same reasoning fails and why. Cite the cards for facts.
6. `## Prediction & Applied Drills`: 5 to 7 drills, each its own paragraph starting exactly `**D1 (prediction).**` or `**D2 (applied).**` and so on in order. Prediction drills ask what will happen before the learner knows. Applied drills ask the learner to inspect or redesign a real system. Drills never contain the answer.

At least 900 words of analysis. Clear prose, bold lead-ins where they help, no filler.

## File 2: `kb/retrieval/pillar_keys/08_key.md`
Answer keys, one block per drill, exactly this shape:

### D1
**Key points:**
- point one
- point two
**Common traps:**
- a typical wrong answer
**Sources:** `[Talk title](../01_talks/<file>.md) [MM:SS]` links that back the key points

Each block has at least 2 key points, at least 1 trap, and at least one linked source with a timestamp.
