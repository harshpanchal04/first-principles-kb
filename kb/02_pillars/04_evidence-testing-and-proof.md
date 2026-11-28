# 04 Evidence, testing and the limits of what a check proves

## Pillar System Map

```mermaid
flowchart TD
    A["Example tests and matching patterns"] -->|"cover only chosen points"| B["Gaps and unknown unknowns"]
    B -->|"are searched by"| C["Generated inputs and seeded simulation"]
    C -->|"need"| D["An oracle that can detect failure"]
    C -->|"need"| E["Replay from a seed"]
    D -->|"turns failures into"| F["Localized and fixable bugs"]
    E -->|"turns failures into"| F
    C -->|"cannot see"| G["Wrong contracts and code outside the harness"]
    G -->|"is covered by"| H["Real hardware and independent checks"]
    H -->|"feeds back into"| C
    B -->|"is also hidden by"| I["Cheap signals and self consistent proofs"]
    I -->|"is tested against"| J["Real numbers and real users"]
    J -->|"supplies"| D
```

Read the map from the top left: a check that covers only chosen points leaves gaps, generation searches the gaps if it has an oracle and a replay, and what the generator cannot see must be covered by an independent source of evidence.

## Prerequisites & Learning Objectives

**Prerequisites.** None. This is a starting pillar, and no earlier pillar is needed.

**Learning objectives.**
- After this chapter you can state what a passing example test, a matching pattern or a proof does and does not establish.
- After this chapter you can explain why a generated test needs both an oracle and a replay mechanism before it is useful.
- After this chapter you can place a failing check on a call chain by using contracts, and say when that localization is only probable.
- After this chapter you can name the assumptions that bound a simulator, a property test or a proof, and say which independent check covers each one.
- After this chapter you can test a claim from a person, a pattern or a customer against real numbers instead of a cheap signal.

## Bedrock Axioms & Progressive Mental Architecture

**Axiom 1. A pass is a statement about the points that were checked, not about the region around them.**
A hand-written example test visits a few points. Hillel Wayne shows an add function with three tests that leaves two quadrants of its input space unvisited ([Hillel Wayne - Beyond Unit Tests: Taking Your Testing to the Next Level - PyCon 2018](../01_talks/5a60393fdf_hillel-wayne-beyond-unit-tests-taking-your-testing-to-the-ne.md) [03:55]).
Will Wilson makes the same point about coverage numbers: 100% branch coverage says nothing about a bug that depends on code running on process A before or after process B ([Autonomous Testing and the Future of Software Development - Will Wilson](../01_talks/dbc4c7e521_autonomous-testing-and-the-future-of-software-development-wi.md) [13:16]).
Knuth gives the numeric version: a constant agreed with a natural expression to 15 decimals and differed at the 16th ([Stanford Lecture: Don Knuth—"A Conjecture That Had To Be True" (2017)](../01_talks/dc93eb83f7_stanford-lecture-don-knuth-a-conjecture-that-had-to-be-true.md) [54:07]).
Carruth adds the time axis: code that passed on every platform can work for five years and then break when infrastructure changes, because the violation stayed latent ([CppCon 2016: Chandler Carruth “Garbage In, Garbage Out: Arguing about Undefined Behavior..."](../01_talks/e2d918fc17_cppcon-2016-chandler-carruth-garbage-in-garbage-out-arguing.md) [13:53]).

**Axiom 2. A check counts only if it can detect the failure, and only if its source is independent of the claim.**
This rests on Axiom 1: if a pass covers only points, the next question is whether a failure at those points would have been seen at all.
Wilson says a test is useless if it cannot tell when it found a bug. Crashes are easy to see, and ACID properties needed whole workloads that check invariants at the end ([Autonomous Testing and the Future of Software Development - Will Wilson](../01_talks/dbc4c7e521_autonomous-testing-and-the-future-of-software-development-wi.md) [24:07]).
Carruth's first principle for a narrow contract is that it must be checkable, so users disagree up front and not later as anger ([CppCon 2016: Chandler Carruth “Garbage In, Garbage Out: Arguing about Undefined Behavior..."](../01_talks/e2d918fc17_cppcon-2016-chandler-carruth-garbage-in-garbage-out-arguing.md) [21:32]).
The same logic applies to claims about a business. In the office hours, the recruiter model was called unvalidated because recruiters say all sorts of things, and the real signal is placements ([Office Hours at Startup School 2013 with Paul Graham and Sam Altman](../01_talks/3cbdd23dbf_office-hours-at-startup-school-2013-with-paul-graham-and-sam.md) [08:30]).
Armstrong shows the failure of an undetected error: a program can return a wrong number and never crash, and he calls these silent and deadly errors the worst kind ([The Do's and Don'ts of Error Handling • Joe Armstrong • GOTO 2018](../01_talks/fc4a6d2d10_the-do-s-and-don-ts-of-error-handling-joe-armstrong-goto-201.md) [32:58]).

**Axiom 3. Checks that people write reach only what people can imagine, so test creation must be generated, not only test execution.**
This rests on Axiom 2: once you know a check needs an oracle, the remaining limit is who supplies the inputs.
Wilson argues that people write tests because they are bad at thinking through branches and interleavings, and that same weakness stops them writing the tests that matter. Tests find regressions but not unknown unknowns ([Autonomous Testing and the Future of Software Development - Will Wilson](../01_talks/dbc4c7e521_autonomous-testing-and-the-future-of-software-development-wi.md) [12:30]).
At FoundationDB the question became how to build a system that forever generates new tests ([Autonomous Testing and the Future of Software Development - Will Wilson](../01_talks/dbc4c7e521_autonomous-testing-and-the-future-of-software-development-wi.md) [15:38]).
Wayne's smaller version is the property test: pick an invariant, such as zero being the identity of addition, and let a tool generate the inputs ([Hillel Wayne - Beyond Unit Tests: Taking Your Testing to the Next Level - PyCon 2018](../01_talks/5a60393fdf_hillel-wayne-beyond-unit-tests-taking-your-testing-to-the-ne.md) [05:29]).
A weaker version of the same failure is intuition: a bright student who "psychs out" easy cases never learns the algebra that the hard case needs ([Oral History of Donald Knuth Part 1](../01_talks/7d767c7a79_oral-history-of-donald-knuth-part-1.md) [25:21]).

**Axiom 4. Generated evidence is useful only if a failure can be replayed and traced to a place.**
This rests on Axiom 3: a generator that finds a failure once is not enough, because a rerun that passes means a fix cannot be verified.
Wilson's root cause of hard distributed bugs is that the execution history is not a pure function of its inputs, so a rerun can work fine (["Testing Distributed Systems w/ Deterministic Simulation" by Will Wilson](../01_talks/1f0cdbfa8e_testing-distributed-systems-w-deterministic-simulation-by-wi.md) [03:12]).
The fix is to make the seed of the random number generator part of the program input (["Testing Distributed Systems w/ Deterministic Simulation" by Will Wilson](../01_talks/1f0cdbfa8e_testing-distributed-systems-w-deterministic-simulation-by-wi.md) [13:57]), and to check determinism by running about 1% of runs twice (["Testing Distributed Systems w/ Deterministic Simulation" by Will Wilson](../01_talks/1f0cdbfa8e_testing-distributed-systems-w-deterministic-simulation-by-wi.md) [14:42]).
Because the same inputs give the same events in the same order, conditional printfs can corner a bug (["Testing Distributed Systems w/ Deterministic Simulation" by Will Wilson](../01_talks/1f0cdbfa8e_testing-distributed-systems-w-deterministic-simulation-by-wi.md) [30:09]).
Wayne's library stores every failure it finds and replays it in later runs ([Hillel Wayne - Beyond Unit Tests: Taking Your Testing to the Next Level - PyCon 2018](../01_talks/5a60393fdf_hillel-wayne-beyond-unit-tests-taking-your-testing-to-the-ne.md) [07:49]).
For placing the fault, contracts at module boundaries make an error land where it is caused ([Hillel Wayne - Beyond Unit Tests: Taking Your Testing to the Next Level - PyCon 2018](../01_talks/5a60393fdf_hillel-wayne-beyond-unit-tests-taking-your-testing-to-the-ne.md) [22:27]).

**Axiom 5. Every harness, simulator and proof has a boundary of assumptions, and evidence outside that boundary is absent, not negative.**
This rests on Axiom 4: replay and localization work inside a model, and the model is itself a claim.
Wilson lists two ways simulation can be wrong: it is not brutal enough, or the team misunderstands an operating system contract such as what fsync guarantees (["Testing Distributed Systems w/ Deterministic Simulation" by Will Wilson](../01_talks/1f0cdbfa8e_testing-distributed-systems-w-deterministic-simulation-by-wi.md) [31:42]).
Code outside the simulation language cannot be tested in it. Early FoundationDB used ZooKeeper, the team found a power safety bug in it, and then replaced it with their own Paxos written in Flow (["Testing Distributed Systems w/ Deterministic Simulation" by Will Wilson](../01_talks/1f0cdbfa8e_testing-distributed-systems-w-deterministic-simulation-by-wi.md) [33:14]).
Armstrong says a proof shows internal self-consistency, not that the program solves the real problem, and proofs do not help if the machine is hit by lightning ([The Do's and Don'ts of Error Handling • Joe Armstrong • GOTO 2018](../01_talks/fc4a6d2d10_the-do-s-and-don-ts-of-error-handling-joe-armstrong-goto-201.md) [02:35]).
His Rump formula example gave wrong answers in 32 bit, 64 bit and 128 bit precision, so more precision and agreement between precisions did not show the answer was right ([The Do's and Don'ts of Error Handling • Joe Armstrong • GOTO 2018](../01_talks/fc4a6d2d10_the-do-s-and-don-ts-of-error-handling-joe-armstrong-goto-201.md) [34:33]).

**Axiom 6. A match across many cases is a reason to ask for a mechanism, not the mechanism.**
This closes the chain: after you accept that evidence has limits, a pattern that survives many checks should trigger a search for an explanation.
Knuth's constant for M rows fit one closed form for M equal to 3, 4, 5 and 6, and he called it a conjecture that had to be true and sent it out for an explanation ([Stanford Lecture: Don Knuth—"A Conjecture That Had To Be True" (2017)](../01_talks/dc93eb83f7_stanford-lecture-don-knuth-a-conjecture-that-had-to-be-true.md) [48:34]).
Walter Stromquist then proved it ([Stanford Lecture: Don Knuth—"A Conjecture That Had To Be True" (2017)](../01_talks/dc93eb83f7_stanford-lecture-don-knuth-a-conjecture-that-had-to-be-true.md) [49:19]).
Knuth is also exact about the scope of his own claim: he only knew the pattern for 3, 4, 5 and 6 rows ([Stanford Lecture: Don Knuth—"A Conjecture That Had To Be True" (2017)](../01_talks/dc93eb83f7_stanford-lecture-don-knuth-a-conjecture-that-had-to-be-true.md) [23:00]).
Two analyses of the binary GCD algorithm agreed to 11 decimals and then differed because of a small periodic wobble ([Stanford Lecture: Don Knuth—"A Conjecture That Had To Be True" (2017)](../01_talks/dc93eb83f7_stanford-lecture-don-knuth-a-conjecture-that-had-to-be-true.md) [54:55]).
His own review failure shows the same gap in a smaller setting: a program that only worked on a test database of size three got an A after a superficial look ([Oral History of Donald Knuth Part 1](../01_talks/7d767c7a79_oral-history-of-donald-knuth-part-1.md) [170:22]).

> **Synthesis Note:** The six axioms form one chain. A pass covers points (1). A check needs an oracle and an independent source (2). Generation reaches beyond imagination (3), and only replay and localization make it usable (4). Every generator has a boundary (5), and a pattern that survives it asks for a mechanism (6). The cards state each link separately. The chain as one argument is my construction.

## Genuine Tensions, Regime Boundaries & Broken Binaries

**Tension 1: can anyone write the tests that matter?**
Wilson says humans who cannot think of all the cases cannot write tests for them ([Autonomous Testing and the Future of Software Development - Will Wilson](../01_talks/dbc4c7e521_autonomous-testing-and-the-future-of-software-development-wi.md) [12:30]). Yet he also says to keep the hand-crafted suite, because humans will find some bugs and computers others ([Autonomous Testing and the Future of Software Development - Will Wilson](../01_talks/dbc4c7e521_autonomous-testing-and-the-future-of-software-development-wi.md) [25:39]).
Wayne is closer to the second view. He tells the learner to write unit tests first and treats the later techniques as a layer on top ([Hillel Wayne - Beyond Unit Tests: Taking Your Testing to the Next Level - PyCon 2018](../01_talks/5a60393fdf_hillel-wayne-beyond-unit-tests-taking-your-testing-to-the-ne.md) [02:24]).
The property test still needs a person to name the invariant, so the human moves from writing cases to writing statements about regions.

**Tension 2: prevent the fault, or survive it?**
Wilson's design finds faults in a lab, where disks fail every two or three minutes instead of every two or three years (["Testing Distributed Systems w/ Deterministic Simulation" by Will Wilson](../01_talks/1f0cdbfa8e_testing-distributed-systems-w-deterministic-simulation-by-wi.md) [21:38]).
Armstrong assumes errors will happen in production. The rule is to log to stable storage and crash, and let a supervisor elsewhere repair ([The Do's and Don'ts of Error Handling • Joe Armstrong • GOTO 2018](../01_talks/fc4a6d2d10_the-do-s-and-don-ts-of-error-handling-joe-armstrong-goto-201.md) [25:54]).
The cards do not set them against each other directly. Armstrong's point that the engineering effort depends on the cost of failure, a 500 million dollar satellite versus music that stops for 30 seconds, gives the boundary ([The Do's and Don'ts of Error Handling • Joe Armstrong • GOTO 2018](../01_talks/fc4a6d2d10_the-do-s-and-don-ts-of-error-handling-joe-armstrong-goto-201.md) [18:56]).

**Tension 3: is a wide contract safer?**
The view Carruth argues against is that defining all behavior removes the problem. He says a wide contract can hide intent and remove the ability to call an input a bug ([CppCon 2016: Chandler Carruth “Garbage In, Garbage Out: Arguing about Undefined Behavior..."](../01_talks/e2d918fc17_cppcon-2016-chandler-carruth-garbage-in-garbage-out-arguing.md) [20:46]).
Google checked its code before defining signed arithmetic and found that hundreds of arithmetic errors would stay bugs forever with no way to find them ([CppCon 2016: Chandler Carruth “Garbage In, Garbage Out: Arguing about Undefined Behavior..."](../01_talks/e2d918fc17_cppcon-2016-chandler-carruth-garbage-in-garbage-out-arguing.md) [37:41]).
Wayne's contracts have the same shape: a violated precondition crashes the program on purpose ([Hillel Wayne - Beyond Unit Tests: Taking Your Testing to the Next Level - PyCon 2018](../01_talks/5a60393fdf_hillel-wayne-beyond-unit-tests-taking-your-testing-to-the-ne.md) [16:15]).

**Tension 4: proof as goal or proof as bounded.**
Knuth treats a proof as the thing a strong pattern asks for, while accepting that some statements may never get a finite proof ([Stanford Lecture: Don Knuth—"A Conjecture That Had To Be True" (2017)](../01_talks/dc93eb83f7_stanford-lecture-don-knuth-a-conjecture-that-had-to-be-true.md) [61:21]).
Armstrong says even a proof does not reach the real problem ([The Do's and Don'ts of Error Handling • Joe Armstrong • GOTO 2018](../01_talks/fc4a6d2d10_the-do-s-and-don-ts-of-error-handling-joe-armstrong-goto-201.md) [02:35]).
Both limit what a pass establishes, from opposite sides: Knuth from the evidence side, Armstrong from the proof side.

**Regime boundaries.**
- **Complex.** The cards label Wilson's two talks, Armstrong and the office hours as Complex. Here the history is not repeatable by default, so autonomous generation with seeds, or isolation and supervision, wins. Hand-written examples lose because the interleavings cannot be listed ([Autonomous Testing and the Future of Software Development - Will Wilson](../01_talks/dbc4c7e521_autonomous-testing-and-the-future-of-software-development-wi.md) [20:16]).
- **Complicated.** The cards label Wayne and Carruth as Complicated. Here a function or a language feature has a specification that can be written down, so properties and contracts win. Wayne limits this: full specification works for pure functions, and mutation, global state and third-party systems make it harder ([Hillel Wayne - Beyond Unit Tests: Taking Your Testing to the Next Level - PyCon 2018](../01_talks/5a60393fdf_hillel-wayne-beyond-unit-tests-taking-your-testing-to-the-ne.md) [21:40]).
- **Multi-regime.** The Knuth lecture is labeled multi-regime. Exact counting by type works for a bounded family, and a pattern outside the checked cases is only a conjecture ([Stanford Lecture: Don Knuth—"A Conjecture That Had To Be True" (2017)](../01_talks/dc93eb83f7_stanford-lecture-don-knuth-a-conjecture-that-had-to-be-true.md) [23:00]).
- **Clear and Chaotic.** Not established by these sources.

**Broken binaries.**
> **Synthesis Note:** The following false trade-offs are my reading of the cards, not claims made by one speaker.

- **Randomness versus repeatability.** Wilson's design has both. The randomness is real, but it comes from a seeded generator the engineer put there on purpose, so any run replays (["Testing Distributed Systems w/ Deterministic Simulation" by Will Wilson](../01_talks/1f0cdbfa8e_testing-distributed-systems-w-deterministic-simulation-by-wi.md) [13:57]).
- **Strong specification versus fast code.** Wayne's contracts may be slow brute-force checks over a fast implementation, because they run in testing and development ([Hillel Wayne - Beyond Unit Tests: Taking Your Testing to the Next Level - PyCon 2018](../01_talks/5a60393fdf_hillel-wayne-beyond-unit-tests-taking-your-testing-to-the-ne.md) [20:54]).
- **Safe checking versus speed.** Android turned on signed overflow checking after looking at performance and security, and called it a clear win ([CppCon 2016: Chandler Carruth “Garbage In, Garbage Out: Arguing about Undefined Behavior..."](../01_talks/e2d918fc17_cppcon-2016-chandler-carruth-garbage-in-garbage-out-arguing.md) [38:27]).
- **Cheap test versus slow feedback.** Wilson gives the latency argument: the cost to fix a bug rises with the time since it was caused, and autonomous testing is parallel, so more compute shortens the gap ([Autonomous Testing and the Future of Software Development - Will Wilson](../01_talks/dbc4c7e521_autonomous-testing-and-the-future-of-software-development-wi.md) [28:47]).

## Worked Example + Counterexample

**Worked example: a function that passes its tests and is still wrong.**

1. **State the claim.** A careful friend writes a max product function. It checks the length, sorts and multiplies the top two. It passes its unit tests, and only about half the room felt confident that code and tests were correct ([Hillel Wayne - Beyond Unit Tests: Taking Your Testing to the Next Level - PyCon 2018](../01_talks/5a60393fdf_hillel-wayne-beyond-unit-tests-taking-your-testing-to-the-ne.md) [09:21]). This is Axiom 1: the pass covers the points tested.
2. **Supply an oracle.** Write a property: the result is at least the product of the first two numbers. The first run fails on an empty list, which is not a valid input, so the strategy gets a minimum size of 2 ([Hillel Wayne - Beyond Unit Tests: Taking Your Testing to the Next Level - PyCon 2018](../01_talks/5a60393fdf_hillel-wayne-beyond-unit-tests-taking-your-testing-to-the-ne.md) [10:08]). This is Axiom 2: a check that fails for the wrong reason says nothing.
3. **Let the tool generate.** The property now fails because the code ignored negative numbers ([Hillel Wayne - Beyond Unit Tests: Taking Your Testing to the Next Level - PyCon 2018](../01_talks/5a60393fdf_hillel-wayne-beyond-unit-tests-taking-your-testing-to-the-ne.md) [10:54]). No human listed that input. This is Axiom 3.
4. **Keep the failure.** The failing input is cached and replayed in every later run, so the fix cannot silently regress ([Hillel Wayne - Beyond Unit Tests: Taking Your Testing to the Next Level - PyCon 2018](../01_talks/5a60393fdf_hillel-wayne-beyond-unit-tests-taking-your-testing-to-the-ne.md) [07:49]). This is Axiom 4.
5. **Localize in a larger system.** If the function sits inside a chain, a brute-force postcondition on it makes a wrong result fail at this function and not later in an integration test ([Hillel Wayne - Beyond Unit Tests: Taking Your Testing to the Next Level - PyCon 2018](../01_talks/5a60393fdf_hillel-wayne-beyond-unit-tests-taking-your-testing-to-the-ne.md) [22:27]). The speaker calls this localization probable, not certain ([Hillel Wayne - Beyond Unit Tests: Taking Your Testing to the Next Level - PyCon 2018](../01_talks/5a60393fdf_hillel-wayne-beyond-unit-tests-taking-your-testing-to-the-ne.md) [23:12]).

**Counterexample: the same reasoning when the oracle's world is wrong.**
The steps above all assume that the property and the environment are correct. Wilson's team ran 5 to 10 million simulation runs per night, and still says the simulation is only as good as the team's understanding of the OS and hardware (["Testing Distributed Systems w/ Deterministic Simulation" by Will Wilson](../01_talks/1f0cdbfa8e_testing-distributed-systems-w-deterministic-simulation-by-wi.md) [31:42]).
On a real power-cycled cluster, one process did not come back. The data files had been synced, but the configuration files were missing or corrupt because apt had not called fsync (["Testing Distributed Systems w/ Deterministic Simulation" by Will Wilson](../01_talks/1f0cdbfa8e_testing-distributed-systems-w-deterministic-simulation-by-wi.md) [34:01]).
No amount of generated input inside Flow could find this, because the installer sat outside the harness. Armstrong's Rump example fails the same way from another side: agreement between three precisions did not show the answer was right ([The Do's and Don'ts of Error Handling • Joe Armstrong • GOTO 2018](../01_talks/fc4a6d2d10_the-do-s-and-don-ts-of-error-handling-joe-armstrong-goto-201.md) [34:33]).
The lesson is Axiom 5. Generation widens the search inside a model, and an independent check on real hardware or a different formula covers the model itself.

> **Synthesis Note:** Whether the Rump formula and the apt case are the same kind of failure is my judgment. Wilson's case is an environment outside the harness. Armstrong's case is a computation whose checks all share the same flaw. What they share, in my reading, is that the passing check and the claim were not independent.

## Prediction & Applied Drills

**D1 (prediction).** A max product function passes unit tests on positive lists. Before you run it, predict what a property test with a minimum list size of 2 and the property "result is at least the product of the first two numbers" will report. Say what the failing output will contain and what happens to that case on the next run.

**D2 (applied).** Take a test suite you work with. Classify each test as a point check or a region check. Find any test that is disabled or called flaky, and ask what it would have warned about. Then write one property and one contract for your most critical function, and say which module a failure of each would point at.

**D3 (prediction).** A simulated system runs about 1% of its runs twice with the same seed and compares the next random number at the end. A developer adds an `if` on the wall clock inside one process. Predict what the comparison shows, how often, and what the team can and cannot conclude from the 1% sample.

**D4 (applied).** A team finds that a dashboard metric matches a model to 15 decimals on every day they checked. Design an evidence plan that separates three outcomes: a true mechanism, a numeric artifact at a far decimal, and a pattern that fails outside the checked cases. Name who outside the team can attack the claim and how fast feedback arrives.

**D5 (prediction).** A founder says recruiters want the product and quotes a very large market figure. Predict which two numbers an interviewer asks for next, and predict how the pitch changes if the figure is smaller and the numbers come from real users.

**D6 (applied).** Two services share a JSON schema and still disagree after a deploy about what happened. Redesign the boundary so that a checker records the order of messages and names the side that broke the agreement. State what the checker does on a violation and which part of the system must stay small and correct.

**D7 (prediction).** A team changes an integer loop index from signed to unsigned to be safe. Predict what happens to the compiler's freedom to widen the index, to the instruction count in the inner loop, and to a tool's ability to report a wrap as an error.
