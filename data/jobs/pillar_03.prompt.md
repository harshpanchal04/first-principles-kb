# Job pillar_03: write pillar chapter "State, time and agreement between replicas"

Pillar summary: Reason about what isolation levels, merges and coordination guarantee, when outcomes can be deterministic without coordination, and what consistency costs across failure domains.
Prerequisite pillars: [Isolation, concurrency and crash-and-repair architecture](02_isolation-concurrency-crash-repair.md); [How representation and contracts shape what you can reason about](06_representation-shapes-reasoning.md); [Simplicity as fewer interactions: coupling and composition](05_simplicity-coupling-and-composition.md)
Pillars that build on this one: none

You write a textbook chapter that builds first-principles understanding across several talks. The talk cards are already evidence-checked. Read every card listed below with the Read tool, in full. Use only what the cards say. Where you connect or infer beyond a card, mark it `> **Synthesis Note:** ...`.

## Talk cards (read all)
- [core] `kb/01_talks/71569fa687_transactions-myths-surprises-and-opportunities-by-martin-kle.md` | link as `["Transactions: myths, surprises and opportunities" by Martin Kleppmann](../01_talks/71569fa687_transactions-myths-surprises-and-opportunities-by-martin-kle.md)` | duration 41:08 | why in this pillar: Shows ACID and isolation names are 1970s implementation details and that cross-service serializability is equivalent to consensus.
- [core] `kb/01_talks/8dfcecdcdf_conflict-resolution-for-eventual-consistency-martin-kleppman.md` | link as `[Conflict Resolution for Eventual Consistency • Martin Kleppmann • GOTO 2016](../01_talks/8dfcecdcdf_conflict-resolution-for-eventual-consistency-martin-kleppman.md)` | duration 51:36 | why in this pillar: Shows offline replicas converge without data loss only with unique IDs, deterministic merges and permanent tombstones.
- [core] `kb/01_talks/3b33f5bdfa_i-see-what-you-mean-by-peter-alvaro.md` | link as `["I See What You Mean" by Peter Alvaro](../01_talks/3b33f5bdfa_i-see-what-you-mean-by-peter-alvaro.md)` | duration 52:29 | why in this pillar: Shows that with explicit time and controlled negation many executions collapse to one meaning without coordination.
- [supporting] `kb/01_talks/489611caf8_joe-armstrong-alan-kay-joe-armstrong-interviews-alan-kay.md` | link as `[Joe Armstrong & Alan Kay - Joe Armstrong interviews Alan Kay](../01_talks/489611caf8_joe-armstrong-alan-kay-joe-armstrong-interviews-alan-kay.md)` | duration 1:16:55 | why in this pillar: Presents McCarthy's situation labels as a way to advance state functionally.
- [supporting] `kb/01_talks/84a34b456f_we-really-don-t-know-how-to-compute-gerald-sussman-2011.md` | link as `["We Really Don't Know How to Compute!" - Gerald Sussman (2011)](../01_talks/84a34b456f_we-really-don-t-know-how-to-compute-gerald-sussman-2011.md)` | duration 1:04:19 | why in this pillar: Proposes cells that monotonically accumulate information and tolerate local contradictions.
- [supporting] `kb/01_talks/4e69550e17_stuart-halloway-narcissistic-design.md` | link as `[Stuart Halloway - Narcissistic Design](../01_talks/4e69550e17_stuart-halloway-narcissistic-design.md)` | duration 37:15 | why in this pillar: Argues update in place makes sharing, distribution, concurrency and caching hard.
- [supporting] `kb/01_talks/49f2e3018d_systems-that-run-forever-self-heal-and-scale-by-joe-armstron.md` | link as `["Systems that run forever self-heal and scale" by Joe Armstrong (2013)](../01_talks/49f2e3018d_systems-that-run-forever-self-heal-and-scale-by-joe-armstron.md)` | duration 1:10:23 | why in this pillar: Shows majority-vote replication hides disagreement and two replicas cannot tell if the survivor is current.

## Hard rules
1. Every major claim links to its talk card and carries a timestamp: `[Talk title](../01_talks/<file>.md) [MM:SS]`, link first, then the timestamp, using timestamps that appear in that card (ledger, mechanics or tables). Never exceed that talk's duration.
2. No outside facts. Write exactly "Not established by these sources" when the cards do not support something.
3. No placeholders, no TODO, no literal `[MM:SS]`.
4. Write files with the Write tool only, at the exact paths below, each in one call. Reply with one line naming the files written. A script (`04_verify.py --pillars`) checks the files on disk.

## File 1: `kb/02_pillars/03_state-time-and-consistency.md`
Start with `# 03 State, time and agreement between replicas`, then these H2 sections with exactly these headings:
1. `## Pillar System Map`: one Mermaid flowchart (```mermaid) of the pillar's causal structure, at least 4 edges and at most 14 nodes. Every node label and edge label in double quotes, no parentheses, quotes, colons or semicolons inside labels. One sentence below it saying how to read it.
2. `## Prerequisites & Learning Objectives`: which prerequisite pillars to finish first (use the links given above), then 4 to 6 learning objectives as "After this chapter you can ..." bullets.
3. `## Bedrock Axioms & Progressive Mental Architecture`: 4 to 6 numbered axioms, each stated precisely, then built up in order so each rests on the previous. Cite talks as in rule 1. Include at least 10 cited claims in the chapter overall, covering every core talk at least once.
4. `## Genuine Tensions, Regime Boundaries & Broken Binaries`: real disagreements between talks (who says what, with citations), the exact boundary conditions where each approach wins or fails (name the system regime: Clear, Complicated, Complex or Chaotic when the cards support it), and false trade-offs that a better design removes (mark your own reasoning as a Synthesis Note).
5. `## Worked Example + Counterexample`: one concrete worked example that applies several axioms step by step, then a counterexample where the same reasoning fails and why. Cite the cards for facts.
6. `## Prediction & Applied Drills`: 5 to 7 drills, each its own paragraph starting exactly `**D1 (prediction).**` or `**D2 (applied).**` and so on in order. Prediction drills ask what will happen before the learner knows. Applied drills ask the learner to inspect or redesign a real system. Drills never contain the answer.

At least 900 words of analysis. Clear prose, bold lead-ins where they help, no filler.

## File 2: `kb/retrieval/pillar_keys/03_key.md`
Answer keys, one block per drill, exactly this shape:

### D1
**Key points:**
- point one
- point two
**Common traps:**
- a typical wrong answer
**Sources:** `[Talk title](../01_talks/<file>.md) [MM:SS]` links that back the key points

Each block has at least 2 key points, at least 1 trap, and at least one linked source with a timestamp.
