# Autonomous Testing and the Future of Software Development - Will Wilson
**Speaker:** Will Wilson | **Duration:** 32:02 | **URL:** https://www.youtube.com/watch?v=fFSPwJFXVlw | **Captions:** auto-en | **Visual Dependency:** low | **Schema:** A | **System Regime:** Complex

> **Core Thesis:** Testing stays miserable because humans hand-write every test; the FoundationDB lesson is to automate test creation, not just execution, so computers explore the vast space of behaviors in parallel and shrink the delay between causing a bug and fixing it.

## Visual Map (Parts -> Connections -> Pattern)
```mermaid
flowchart TD
    A["Humans hand write every test"] -->|"leads to"| B["Flaky and fragile tests"]
    A -->|"leads to"| C["Tests miss unknown unknowns"]
    B --> D["Tests ignored or disabled"]
    C --> D
    A -->|"answered by"| E["Autonomous testing"]
    E -->|"explores"| F["Huge space of execution histories"]
    F -->|"needs"| G["Software in a testable form and a test oracle"]
    E -->|"runs in parallel on many CPUs"| H["Low latency from bug cause to fix"]
    H -->|"cheaper fixes feed"| E
```

| Conventional Assumption | First-Principles Reality | Concrete Story / Proof Anchor |
| :--- | :--- | :--- |
| Software is special because Moore's law gives it exponential growth. | Exponential growth is common when a technology is primitive. It signals that software is early, not special. | Three wrong slides: productivity, steam engine efficiency, industrial diamonds, each looking like Moore's law [01:40] |
| Automated testing is already automated. | Only the execution of tests is automated. A human still builds every test by hand. | Having Jenkins run your tests is the dumbest part to automate [14:05] |
| A well written test suite eventually covers what matters. | Humans who cannot think of all the cases cannot write the tests for them. Tests catch regressions, not unknown unknowns. | 100% branch coverage still misses a bug that depends on code running on process A before or after process B [13:16] |
| A flaky or fragile test is a nuisance you can ignore. | Ignored tests hide real outages. | A post-mortem where the check-in that caused a giant outage also disabled the test that would have warned them [10:11] |
| Turing's result means software can never test software. | The objection is nearly trivial. Computers only need to be better, faster, more scalable or different from humans, not perfect. | The Riemann hypothesis example of a program that crashes only if it is true [18:43] |

## Core Mechanics & Invariants
- **Moore's law reframed:** The speaker shows three graphs that are not Moore's law (productivity, steam engine efficiency, industrial diamonds) to argue that exponential growth is easy when the technology is primitive. Software is early, has not yet trailed off into a logistic curve, and most software is not yet written, so process improvements have a long time to pay off [02:26].
- **Where to look for radical change:** The heuristic is to look where things are currently most awful. The speaker cites an analyst estimate that 30% of software effort goes to testing or QA and says that, counting bug fixing, workarounds and outages, their own figure is at least 50% [05:32].
- **Three reasons testing is miserable:** Tests are non-deterministic, tests are fragile, and tests are not testing the right stuff [07:52]. FoundationDB answered the first with deterministic simulation [08:39].
- **Fragility mechanism:** A test that records inputs, such as holding the right arrow for 6.7 seconds, then pressing jump for 3.2 seconds, then shooting the bad guy, breaks when the level layout, physics engine, input sampling rate or computer changes. In distributed systems, a replayed series of events diverges if something changes near the start [09:26].
- **The analytic argument against hand-written tests:** People write tests because they are bad at thinking through control flow branches, thread interleavings and failure points in distributed algorithms. That same weakness stops them writing the tests that matter. If they could, they would have written the code correctly first [12:30].
- **The real problem and the shift of mindset:** The speaker says testing is still totally manual. At FoundationDB the question was not how to write tests to cover new functionality, but how to write a system that forever generates new and interesting tests for it. The speaker names this autonomous testing: automated creation plus automated execution [15:38].
- **Examples of autonomous testing:** Fuzzing feeds millions of random strings into a parser that reads untrusted network bytes. Property based testing builds a specification of a contract and lets the computer search for counterexamples. The speaker says it was used heavily on the FoundationDB document layer [17:09].
- **Size of the space:** Finding a bug means exploring all possible execution histories, a space of size 256 raised to the power of the number of bytes of input the program has received [20:16].
- **Tuning the explorer:** At FoundationDB the effort went into making bugs turn up more often and tuning random number generators so that processes crash often enough to find interesting behavior but not so often that no progress is made [21:03].
- **Simulation as a pure function:** The simulation system wrangled a stateful distributed system into a box that takes a random seed as input, pretending it was a pure function [22:36].
- **Test oracles:** A test is useless if it cannot tell when it found a bug. Crashes, out of memory and fired asserts are easy to detect. Graphical bugs, such as a border five pixels too far right or a purple screen, are hard. FoundationDB needed whole workloads that set up ACID invariants and check them at the end [24:07].
- **Latency argument:** The effort to fix a bug is strongly tied to the time since it was caused. A pre-submit hook with the diff in front of you is the best case. A bug that survives four more years and surfaces at night in a call from the largest production customer is the worst [27:59]. Autonomous testing is embarrassingly parallel, so a million CPU seconds can run in one or five seconds on a million cores [28:47].

> **Extractor Note:** The caption reads "I'm does law" after the parallelism claim. This is a garbled auto-caption term, and the transcript does not say what law is meant.

## Failure Modes, Incentives & Boundary Conditions
- **Flaky tests invite dismissal:** When a test fails one in a hundred or one in 10,000 runs, there is no confidence that a fix worked. The temptation is to call it a known flaky test and ignore it, and sometimes it was a real problem [07:52].
- **Tests that fail open:** A test can keep passing after a change but for a totally different reason than before, which gives false confidence. The speaker says people do not have a great answer to this [10:57].
- **Coverage metrics mislead:** 100% branch coverage on a distributed system says nothing about ordering bugs between processes. A Python interpreter with 100% branch coverage still leaves an infinite mountain of behavior untested [13:16].
- **Silent failure of the explorer:** If the knobs and random number generators are tuned wrong, the tests say everything is good. The speaker says this takes deep system knowledge, is draining work, and needs a side channel that is hopefully not your customers [21:03].
- **Retrofit barrier:** Autonomous techniques depend on the software being in the right form. FoundationDB was built with great foresight for simulation. Most people work on a huge Java system from the 1990s, or lack the time to spend a year writing a simulator first, so applying these techniques after the fact is almost impossible and limits adoption [22:36].
- **Oracle difficulty depends on the domain:** If only crashes matter, detection is easy. If invariants are complex, as with ACID properties, detection needs dedicated workloads [24:07].
- **Do not discard human tests:** The speaker says to keep the hand-crafted suite. Humans will find some bugs and computers others, because a computer is a total alien that is good at what humans are bad at thinking about [25:39].
- **Open question the speaker admits:** The speaker does not know what it takes to make autonomous testing universal, like the compiler, and says a new company is trying to find out. Product details beyond a prototype and a technical roadmap are not given [30:20].

> **Extractor Note:** The caption renders the objection as "the turing halting theorem". This is quoted as heard and may be a mis-transcription of a named result. The speaker also compares it with the CAP theorem argument and calls both nearly trivial impossibility results [18:43].

## See the Matrix (3 Questions to Ask in the Wild)
1. When a test in this codebase fails often, does the team fix it, ignore it, or disable it, and has a disabled test ever hidden a real outage?
2. Does anyone on the team own a generator, fuzzer or property check that creates new test inputs, or does every test case come from a person typing it?
3. How many hours pass between a change that introduces a bug and the first run that reports it, and could spending more compute shrink that gap?

<details>
<summary><strong>Timestamped Evidence Ledger (Click to expand)</strong></summary>

| # | Time | Claim | Verbatim Transcript Snippet |
| :--- | :--- | :--- | :--- |
| 1 | [02:26] | Exponential growth is easy when a technology is primitive. | "exponential growth is really really easy when what you have is really really primitive" |
| 2 | [11:43] | Humans are bad at reasoning about control flow, which is why tests exist. | "human beings are astonishingly bad at thinking through all the possible branches of control flow that a program could take" |
| 3 | [12:30] | Tests find regressions but not unknown unknowns. | "tests can be useful for turning up regressions but almost completely useless for telling you about unknown unknowns" |
| 4 | [14:05] | Only test execution is automated today. | "we've automated the absolute dumbest part of it which is executing the tests and running them" |
| 5 | [15:38] | FoundationDB asked for a generator of tests, not a set of tests. | "how can I write a system that will forever be generating new and interesting tests that will exercise this" |
| 6 | [20:16] | The search space is 256 to the power of input bytes received. | "256 raised to the power of the number of bytes of input your program has ever received" |
| 7 | [21:03] | Fault injection rate must be tuned to be useful. | "tweaking the random number generators so that you have processes crashing just often enough to turn up interesting behavior" |
| 8 | [27:12] | Fix effort grows with time since the bug was caused. | "the amount of effort it takes to fix a bug is extremely strongly tied to how long it's been since that bug was caused" |
| 9 | [28:47] | Autonomous testing is parallel and can cut latency. | "it's an embarrassingly parallel problem you can get a million CPU seconds of testing done in one second or five seconds" |

</details>
