# Job pillar_01: write pillar chapter "Why complex systems stay up: margins, drift and operator resilience"

Pillar summary: Reason about why accidents are rare, how pressure erodes safety margins, and why resilience comes from people adapting the system as found rather than from design-time reliability.
Prerequisite pillars: none (this is a starting pillar)
Pillars that build on this one: [Isolation, concurrency and crash-and-repair architecture](02_isolation-concurrency-crash-repair.md)

You write a textbook chapter that builds first-principles understanding across several talks. The talk cards are already evidence-checked. Read every card listed below with the Read tool, in full. Use only what the cards say. Where you connect or infer beyond a card, mark it `> **Synthesis Note:** ...`.

## Talk cards (read all)
- [core] `kb/01_talks/2d3534379e_velocity-2012-richard-cook-how-complex-systems-fail.md` | link as `[Velocity 2012: Richard Cook, "How Complex Systems Fail"](../01_talks/2d3534379e_velocity-2012-richard-cook-how-complex-systems-fail.md)` | duration 28:21 | why in this pillar: Separates the system as imagined from the system as found and argues that operators, not designs, keep systems up.
- [core] `kb/01_talks/973696ba3c_velocity-ny-2013-richard-cook-resilience-in-complex-adaptive.md` | link as `[Velocity NY 2013: Richard Cook, "Resilience In Complex Adaptive Systems"](../01_talks/973696ba3c_velocity-ny-2013-richard-cook-resilience-in-complex-adaptive.md)` | duration 19:10 | why in this pillar: Shows economic pressure pushing the operating point toward the accident boundary and margins eroding when crossed without harm.
- [core] `kb/01_talks/24d403c263_cppcon-2019-matt-godbolt-compiler-explorer-behind-the-scenes.md` | link as `[CppCon 2019: Matt Godbolt “Compiler Explorer: Behind The Scenes”](../01_talks/24d403c263_cppcon-2019-matt-godbolt-compiler-explorer-behind-the-scenes.md)` | duration 1:00:21 | why in this pillar: Real outages of a volunteer service came from hidden state, edge-cache propagation and unmonitored resources draining silently.
- [supporting] `kb/01_talks/fc4a6d2d10_the-do-s-and-don-ts-of-error-handling-joe-armstrong-goto-201.md` | link as `[The Do's and Don'ts of Error Handling • Joe Armstrong • GOTO 2018](../01_talks/fc4a6d2d10_the-do-s-and-don-ts-of-error-handling-joe-armstrong-goto-201.md)` | duration 45:31 | why in this pillar: Argues failure cannot be eliminated and that silent wrong values are worse than noisy crashes.
- [supporting] `kb/01_talks/1f0cdbfa8e_testing-distributed-systems-w-deterministic-simulation-by-wi.md` | link as `["Testing Distributed Systems w/ Deterministic Simulation" by Will Wilson](../01_talks/1f0cdbfa8e_testing-distributed-systems-w-deterministic-simulation-by-wi.md)` | duration 40:20 | why in this pillar: Shows failures are correlated, so independent-random models hide cascades.
- [supporting] `kb/01_talks/df397a54d7_robust-first-computing-demon-horde-sort-full-version.md` | link as `[Robust-first computing: Demon Horde Sort (full version)](../01_talks/df397a54d7_robust-first-computing-demon-horde-sort-full-version.md)` | duration 27:13 | why in this pillar: Demonstrates a computation that keeps rebuilding itself instead of trusting earlier steps or detecting damage.
- [supporting] `kb/01_talks/3b92fecad4_cybersecurity-as-realpolitik-by-dan-geer-presented-at-black.md` | link as `[Cybersecurity as Realpolitik by Dan Geer presented at Black Hat USA 2014](../01_talks/3b92fecad4_cybersecurity-as-realpolitik-by-dan-geer-presented-at-black.md)` | duration 54:35 | why in this pillar: Names dependence on expectations of system state as the root cause of risk.

## Hard rules
1. Every major claim links to its talk card and carries a timestamp: `[Talk title](../01_talks/<file>.md) [MM:SS]`, link first, then the timestamp, using timestamps that appear in that card (ledger, mechanics or tables). Never exceed that talk's duration.
2. No outside facts. Write exactly "Not established by these sources" when the cards do not support something.
3. No placeholders, no TODO, no literal `[MM:SS]`.
4. Write files with the Write tool only, at the exact paths below, each in one call. Reply with one line naming the files written. A script (`04_verify.py --pillars`) checks the files on disk.

## File 1: `kb/02_pillars/01_failure-margins-operator-resilience.md`
Start with `# 01 Why complex systems stay up: margins, drift and operator resilience`, then these H2 sections with exactly these headings:
1. `## Pillar System Map`: one Mermaid flowchart (```mermaid) of the pillar's causal structure, at least 4 edges and at most 14 nodes. Every node label and edge label in double quotes, no parentheses, quotes, colons or semicolons inside labels. One sentence below it saying how to read it.
2. `## Prerequisites & Learning Objectives`: which prerequisite pillars to finish first (use the links given above), then 4 to 6 learning objectives as "After this chapter you can ..." bullets.
3. `## Bedrock Axioms & Progressive Mental Architecture`: 4 to 6 numbered axioms, each stated precisely, then built up in order so each rests on the previous. Cite talks as in rule 1. Include at least 10 cited claims in the chapter overall, covering every core talk at least once.
4. `## Genuine Tensions, Regime Boundaries & Broken Binaries`: real disagreements between talks (who says what, with citations), the exact boundary conditions where each approach wins or fails (name the system regime: Clear, Complicated, Complex or Chaotic when the cards support it), and false trade-offs that a better design removes (mark your own reasoning as a Synthesis Note).
5. `## Worked Example + Counterexample`: one concrete worked example that applies several axioms step by step, then a counterexample where the same reasoning fails and why. Cite the cards for facts.
6. `## Prediction & Applied Drills`: 5 to 7 drills, each its own paragraph starting exactly `**D1 (prediction).**` or `**D2 (applied).**` and so on in order. Prediction drills ask what will happen before the learner knows. Applied drills ask the learner to inspect or redesign a real system. Drills never contain the answer.

At least 900 words of analysis. Clear prose, bold lead-ins where they help, no filler.

## File 2: `kb/retrieval/pillar_keys/01_key.md`
Answer keys, one block per drill, exactly this shape:

### D1
**Key points:**
- point one
- point two
**Common traps:**
- a typical wrong answer
**Sources:** `[Talk title](../01_talks/<file>.md) [MM:SS]` links that back the key points

Each block has at least 2 key points, at least 1 trap, and at least one linked source with a timestamp.
