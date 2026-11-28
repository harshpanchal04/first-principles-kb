# Job pillar_06: write pillar chapter "How representation and contracts shape what you can reason about"

Pillar summary: Reason about how the choice of representation, type or contract decides which errors are expressible, which optimizations are possible and which strategies stay open.
Prerequisite pillars: none (this is a starting pillar)
Pillars that build on this one: [State, time and agreement between replicas](03_state-time-and-consistency.md); [Immediate feedback between a change and its effect](07_immediate-feedback-for-creators.md)

You write a textbook chapter that builds first-principles understanding across several talks. The talk cards are already evidence-checked. Read every card listed below with the Read tool, in full. Use only what the cards say. Where you connect or infer beyond a card, mark it `> **Synthesis Note:** ...`.

## Talk cards (read all)
- [core] `kb/01_talks/962bfd0385_the-simple-essence-of-automatic-differentiation-conal-elliot.md` | link as `[The Simple Essence of Automatic Differentiation - Conal Elliott](../01_talks/962bfd0385_the-simple-essence-of-automatic-differentiation-conal-elliot.md)` | duration 1:30:45 | why in this pillar: Shows a derivative is a linear map and that forward mode, reverse mode and backprop are representations of it.
- [core] `kb/01_talks/d1169a82d4_domain-modeling-made-functional-scott-wlaschin.md` | link as `[Domain Modeling Made Functional - Scott Wlaschin](../01_talks/d1169a82d4_domain-modeling-made-functional-scott-wlaschin.md)` | duration 51:40 | why in this pillar: Shows types as sets of values make illegal states unrepresentable and force precise business questions.
- [core] `kb/01_talks/f2aeb9e9c5_four-solutions-to-a-trivial-problem-guy-steele-jr.md` | link as `[Four Solutions to a Trivial Problem - Guy Steele Jr.](../01_talks/f2aeb9e9c5_four-solutions-to-a-trivial-problem-guy-steele-jr.md)` | duration 1:01:47 | why in this pillar: Shows that saying what to compute defers the sequential or parallel decision to the compiler.
- [core] `kb/01_talks/e2d918fc17_cppcon-2016-chandler-carruth-garbage-in-garbage-out-arguing.md` | link as `[CppCon 2016: Chandler Carruth “Garbage In, Garbage Out: Arguing about Undefined Behavior..."](../01_talks/e2d918fc17_cppcon-2016-chandler-carruth-garbage-in-garbage-out-arguing.md)` | duration 57:39 | why in this pillar: Gives four principles for when a narrow contract is justified and shows a defined result can still be wrong.
- [supporting] `kb/01_talks/3b33f5bdfa_i-see-what-you-mean-by-peter-alvaro.md` | link as `["I See What You Mean" by Peter Alvaro](../01_talks/3b33f5bdfa_i-see-what-you-mean-by-peter-alvaro.md)` | duration 52:29 | why in this pillar: Treats program meaning as the data that makes the program true.
- [supporting] `kb/01_talks/84a34b456f_we-really-don-t-know-how-to-compute-gerald-sussman-2011.md` | link as `["We Really Don't Know How to Compute!" - Gerald Sussman (2011)](../01_talks/84a34b456f_we-really-don-t-know-how-to-compute-gerald-sussman-2011.md)` | duration 1:04:19 | why in this pillar: Replaces one-answer variables with cells that accumulate partial information with provenance.
- [supporting] `kb/01_talks/78d2514fad_brian-goetz-stewardship-the-sobering-parts.md` | link as `[Brian Goetz - Stewardship: the Sobering Parts](../01_talks/78d2514fad_brian-goetz-stewardship-the-sobering-parts.md)` | duration 1:03:31 | why in this pillar: Shows the VM optimizes code abstraction but every object pays for identity in data abstraction.
- [supporting] `kb/01_talks/15fc271324_jim-keller-moores-law-is-not-dead.md` | link as `[Jim Keller: Moore’s Law is Not Dead](../01_talks/15fc271324_jim-keller-moores-law-is-not-dead.md)` | duration 1:04:53 | why in this pillar: Argues abstraction layers are how small human effort reaches very large computation.

## Hard rules
1. Every major claim links to its talk card and carries a timestamp: `[Talk title](../01_talks/<file>.md) [MM:SS]`, link first, then the timestamp, using timestamps that appear in that card (ledger, mechanics or tables). Never exceed that talk's duration.
2. No outside facts. Write exactly "Not established by these sources" when the cards do not support something.
3. No placeholders, no TODO, no literal `[MM:SS]`.
4. Write files with the Write tool only, at the exact paths below, each in one call. Reply with one line naming the files written. A script (`04_verify.py --pillars`) checks the files on disk.

## File 1: `kb/02_pillars/06_representation-shapes-reasoning.md`
Start with `# 06 How representation and contracts shape what you can reason about`, then these H2 sections with exactly these headings:
1. `## Pillar System Map`: one Mermaid flowchart (```mermaid) of the pillar's causal structure, at least 4 edges and at most 14 nodes. Every node label and edge label in double quotes, no parentheses, quotes, colons or semicolons inside labels. One sentence below it saying how to read it.
2. `## Prerequisites & Learning Objectives`: which prerequisite pillars to finish first (use the links given above), then 4 to 6 learning objectives as "After this chapter you can ..." bullets.
3. `## Bedrock Axioms & Progressive Mental Architecture`: 4 to 6 numbered axioms, each stated precisely, then built up in order so each rests on the previous. Cite talks as in rule 1. Include at least 10 cited claims in the chapter overall, covering every core talk at least once.
4. `## Genuine Tensions, Regime Boundaries & Broken Binaries`: real disagreements between talks (who says what, with citations), the exact boundary conditions where each approach wins or fails (name the system regime: Clear, Complicated, Complex or Chaotic when the cards support it), and false trade-offs that a better design removes (mark your own reasoning as a Synthesis Note).
5. `## Worked Example + Counterexample`: one concrete worked example that applies several axioms step by step, then a counterexample where the same reasoning fails and why. Cite the cards for facts.
6. `## Prediction & Applied Drills`: 5 to 7 drills, each its own paragraph starting exactly `**D1 (prediction).**` or `**D2 (applied).**` and so on in order. Prediction drills ask what will happen before the learner knows. Applied drills ask the learner to inspect or redesign a real system. Drills never contain the answer.

At least 900 words of analysis. Clear prose, bold lead-ins where they help, no filler.

## File 2: `kb/retrieval/pillar_keys/06_key.md`
Answer keys, one block per drill, exactly this shape:

### D1
**Key points:**
- point one
- point two
**Common traps:**
- a typical wrong answer
**Sources:** `[Talk title](../01_talks/<file>.md) [MM:SS]` links that back the key points

Each block has at least 2 key points, at least 1 trap, and at least one linked source with a timestamp.
