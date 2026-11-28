# Job pillar_04: write pillar chapter "Evidence, testing and the limits of what a check proves"

Pillar summary: Reason about what a passing test, a matching pattern, a proof or a customer claim does and does not establish, and how to generate stronger evidence automatically.
Prerequisite pillars: none (this is a starting pillar)
Pillars that build on this one: none

You write a textbook chapter that builds first-principles understanding across several talks. The talk cards are already evidence-checked. Read every card listed below with the Read tool, in full. Use only what the cards say. Where you connect or infer beyond a card, mark it `> **Synthesis Note:** ...`.

## Talk cards (read all)
- [core] `kb/01_talks/1f0cdbfa8e_testing-distributed-systems-w-deterministic-simulation-by-wi.md` | link as `["Testing Distributed Systems w/ Deterministic Simulation" by Will Wilson](../01_talks/1f0cdbfa8e_testing-distributed-systems-w-deterministic-simulation-by-wi.md)` | duration 40:20 | why in this pillar: Makes execution a pure function of a seed so the simulator injects all faults on purpose and every bug replays.
- [core] `kb/01_talks/dbc4c7e521_autonomous-testing-and-the-future-of-software-development-wi.md` | link as `[Autonomous Testing and the Future of Software Development - Will Wilson](../01_talks/dbc4c7e521_autonomous-testing-and-the-future-of-software-development-wi.md)` | duration 32:02 | why in this pillar: Argues only test execution is automated and test creation must be automated to reach unknown unknowns.
- [core] `kb/01_talks/5a60393fdf_hillel-wayne-beyond-unit-tests-taking-your-testing-to-the-ne.md` | link as `[Hillel Wayne - Beyond Unit Tests: Taking Your Testing to the Next Level - PyCon 2018](../01_talks/5a60393fdf_hillel-wayne-beyond-unit-tests-taking-your-testing-to-the-ne.md)` | duration 29:21 | why in this pillar: Shows example tests cover a few points, while property tests and contracts cover regions and localize failures.
- [core] `kb/01_talks/dc93eb83f7_stanford-lecture-don-knuth-a-conjecture-that-had-to-be-true.md` | link as `[Stanford Lecture: Don Knuth—"A Conjecture That Had To Be True" (2017)](../01_talks/dc93eb83f7_stanford-lecture-don-knuth-a-conjecture-that-had-to-be-true.md)` | duration 1:07:02 | why in this pillar: Shows agreement to many digits is evidence that asks for an explanation, not proof.
- [core] `kb/01_talks/3cbdd23dbf_office-hours-at-startup-school-2013-with-paul-graham-and-sam.md` | link as `[Office Hours at Startup School 2013 with Paul Graham and Sam Altman](../01_talks/3cbdd23dbf_office-hours-at-startup-school-2013-with-paul-graham-and-sam.md)` | duration 29:08 | why in this pillar: Tests founders' claims against placements, real users and real numbers instead of cheap signals.
- [core] `kb/01_talks/7d767c7a79_oral-history-of-donald-knuth-part-1.md` | link as `[Oral History of Donald Knuth Part 1](../01_talks/7d767c7a79_oral-history-of-donald-knuth-part-1.md)` | duration 3:07:26 | why in this pillar: Shows intuition covers only easy cases and that the hard case needs the formal tool the student skipped.
- [supporting] `kb/01_talks/e2d918fc17_cppcon-2016-chandler-carruth-garbage-in-garbage-out-arguing.md` | link as `[CppCon 2016: Chandler Carruth “Garbage In, Garbage Out: Arguing about Undefined Behavior..."](../01_talks/e2d918fc17_cppcon-2016-chandler-carruth-garbage-in-garbage-out-arguing.md)` | duration 57:39 | why in this pillar: Shows that passing every test on every platform is no evidence about a contract violation without checking tools.
- [supporting] `kb/01_talks/fc4a6d2d10_the-do-s-and-don-ts-of-error-handling-joe-armstrong-goto-201.md` | link as `[The Do's and Don'ts of Error Handling • Joe Armstrong • GOTO 2018](../01_talks/fc4a6d2d10_the-do-s-and-don-ts-of-error-handling-joe-armstrong-goto-201.md)` | duration 45:31 | why in this pillar: Argues a proof shows self-consistency, not that the program solves the real problem.

## Hard rules
1. Every major claim links to its talk card and carries a timestamp: `[Talk title](../01_talks/<file>.md) [MM:SS]`, link first, then the timestamp, using timestamps that appear in that card (ledger, mechanics or tables). Never exceed that talk's duration.
2. No outside facts. Write exactly "Not established by these sources" when the cards do not support something.
3. No placeholders, no TODO, no literal `[MM:SS]`.
4. Write files with the Write tool only, at the exact paths below, each in one call. Reply with one line naming the files written. A script (`04_verify.py --pillars`) checks the files on disk.

## File 1: `kb/02_pillars/04_evidence-testing-and-proof.md`
Start with `# 04 Evidence, testing and the limits of what a check proves`, then these H2 sections with exactly these headings:
1. `## Pillar System Map`: one Mermaid flowchart (```mermaid) of the pillar's causal structure, at least 4 edges and at most 14 nodes. Every node label and edge label in double quotes, no parentheses, quotes, colons or semicolons inside labels. One sentence below it saying how to read it.
2. `## Prerequisites & Learning Objectives`: which prerequisite pillars to finish first (use the links given above), then 4 to 6 learning objectives as "After this chapter you can ..." bullets.
3. `## Bedrock Axioms & Progressive Mental Architecture`: 4 to 6 numbered axioms, each stated precisely, then built up in order so each rests on the previous. Cite talks as in rule 1. Include at least 10 cited claims in the chapter overall, covering every core talk at least once.
4. `## Genuine Tensions, Regime Boundaries & Broken Binaries`: real disagreements between talks (who says what, with citations), the exact boundary conditions where each approach wins or fails (name the system regime: Clear, Complicated, Complex or Chaotic when the cards support it), and false trade-offs that a better design removes (mark your own reasoning as a Synthesis Note).
5. `## Worked Example + Counterexample`: one concrete worked example that applies several axioms step by step, then a counterexample where the same reasoning fails and why. Cite the cards for facts.
6. `## Prediction & Applied Drills`: 5 to 7 drills, each its own paragraph starting exactly `**D1 (prediction).**` or `**D2 (applied).**` and so on in order. Prediction drills ask what will happen before the learner knows. Applied drills ask the learner to inspect or redesign a real system. Drills never contain the answer.

At least 900 words of analysis. Clear prose, bold lead-ins where they help, no filler.

## File 2: `kb/retrieval/pillar_keys/04_key.md`
Answer keys, one block per drill, exactly this shape:

### D1
**Key points:**
- point one
- point two
**Common traps:**
- a typical wrong answer
**Sources:** `[Talk title](../01_talks/<file>.md) [MM:SS]` links that back the key points

Each block has at least 2 key points, at least 1 trap, and at least one linked source with a timestamp.
