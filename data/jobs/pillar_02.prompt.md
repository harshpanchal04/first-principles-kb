# Job pillar_02: write pillar chapter "Isolation, concurrency and crash-and-repair architecture"

Pillar summary: Reason about how isolated units that share nothing, exchange messages and let others repair them give fault tolerance and scale, and what each concurrency model costs.
Prerequisite pillars: [Why complex systems stay up: margins, drift and operator resilience](01_failure-margins-operator-resilience.md)
Pillars that build on this one: [State, time and agreement between replicas](03_state-time-and-consistency.md)

You write a textbook chapter that builds first-principles understanding across several talks. The talk cards are already evidence-checked. Read every card listed below with the Read tool, in full. Use only what the cards say. Where you connect or infer beyond a card, mark it `> **Synthesis Note:** ...`.

## Talk cards (read all)
- [core] `kb/01_talks/49f2e3018d_systems-that-run-forever-self-heal-and-scale-by-joe-armstron.md` | link as `["Systems that run forever self-heal and scale" by Joe Armstrong (2013)](../01_talks/49f2e3018d_systems-that-run-forever-self-heal-and-scale-by-joe-armstron.md)` | duration 1:10:23 | why in this pillar: Derives fault tolerance from isolated processes on at least two machines that copy data and detect each other's failure.
- [core] `kb/01_talks/fc4a6d2d10_the-do-s-and-don-ts-of-error-handling-joe-armstrong-goto-201.md` | link as `[The Do's and Don'ts of Error Handling • Joe Armstrong • GOTO 2018](../01_talks/fc4a6d2d10_the-do-s-and-don-ts-of-error-handling-joe-armstrong-goto-201.md)` | duration 45:31 | why in this pillar: Argues the process that finds an error may be the broken one, so it should crash and a supervisor elsewhere should repair it.
- [core] `kb/01_talks/489611caf8_joe-armstrong-alan-kay-joe-armstrong-interviews-alan-kay.md` | link as `[Joe Armstrong & Alan Kay - Joe Armstrong interviews Alan Kay](../01_talks/489611caf8_joe-armstrong-alan-kay-joe-armstrong-interviews-alan-kay.md)` | duration 1:16:55 | why in this pillar: Makes the protected computer-like object exchanging messages the unit of design for internet-scale systems.
- [core] `kb/01_talks/df397a54d7_robust-first-computing-demon-horde-sort-full-version.md` | link as `[Robust-first computing: Demon Horde Sort (full version)](../01_talks/df397a54d7_robust-first-computing-demon-horde-sort-full-version.md)` | duration 27:13 | why in this pillar: Shows local elements with no center or global address space sorting data and recovering from damage.
- [core] `kb/01_talks/34e720c7f6_ryan-dahl-history-of-node-js.md` | link as `[Ryan Dahl - History of Node.js](../01_talks/34e720c7f6_ryan-dahl-history-of-node-js.md)` | duration 1:03:41 | why in this pillar: Contrasts process-per-request cost with a single non-blocking thread and shows one blocking call breaks the model.
- [supporting] `kb/01_talks/779662ec38_alto-system-project-dan-ingalls-demonstrates-smalltalk.md` | link as `[Alto System Project: Dan Ingalls demonstrates Smalltalk](../01_talks/779662ec38_alto-system-project-dan-ingalls-demonstrates-smalltalk.md)` | duration 2:08:02 | why in this pillar: Shows a message-sending system where every part, including stack frames, is an object that can be changed while it runs.

## Hard rules
1. Every major claim links to its talk card and carries a timestamp: `[Talk title](../01_talks/<file>.md) [MM:SS]`, link first, then the timestamp, using timestamps that appear in that card (ledger, mechanics or tables). Never exceed that talk's duration.
2. No outside facts. Write exactly "Not established by these sources" when the cards do not support something.
3. No placeholders, no TODO, no literal `[MM:SS]`.
4. Write files with the Write tool only, at the exact paths below, each in one call. Reply with one line naming the files written. A script (`04_verify.py --pillars`) checks the files on disk.

## File 1: `kb/02_pillars/02_isolation-concurrency-crash-repair.md`
Start with `# 02 Isolation, concurrency and crash-and-repair architecture`, then these H2 sections with exactly these headings:
1. `## Pillar System Map`: one Mermaid flowchart (```mermaid) of the pillar's causal structure, at least 4 edges and at most 14 nodes. Every node label and edge label in double quotes, no parentheses, quotes, colons or semicolons inside labels. One sentence below it saying how to read it.
2. `## Prerequisites & Learning Objectives`: which prerequisite pillars to finish first (use the links given above), then 4 to 6 learning objectives as "After this chapter you can ..." bullets.
3. `## Bedrock Axioms & Progressive Mental Architecture`: 4 to 6 numbered axioms, each stated precisely, then built up in order so each rests on the previous. Cite talks as in rule 1. Include at least 10 cited claims in the chapter overall, covering every core talk at least once.
4. `## Genuine Tensions, Regime Boundaries & Broken Binaries`: real disagreements between talks (who says what, with citations), the exact boundary conditions where each approach wins or fails (name the system regime: Clear, Complicated, Complex or Chaotic when the cards support it), and false trade-offs that a better design removes (mark your own reasoning as a Synthesis Note).
5. `## Worked Example + Counterexample`: one concrete worked example that applies several axioms step by step, then a counterexample where the same reasoning fails and why. Cite the cards for facts.
6. `## Prediction & Applied Drills`: 5 to 7 drills, each its own paragraph starting exactly `**D1 (prediction).**` or `**D2 (applied).**` and so on in order. Prediction drills ask what will happen before the learner knows. Applied drills ask the learner to inspect or redesign a real system. Drills never contain the answer.

At least 900 words of analysis. Clear prose, bold lead-ins where they help, no filler.

## File 2: `kb/retrieval/pillar_keys/02_key.md`
Answer keys, one block per drill, exactly this shape:

### D1
**Key points:**
- point one
- point two
**Common traps:**
- a typical wrong answer
**Sources:** `[Talk title](../01_talks/<file>.md) [MM:SS]` links that back the key points

Each block has at least 2 key points, at least 1 trap, and at least one linked source with a timestamp.
