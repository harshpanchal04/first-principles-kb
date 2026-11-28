# "We Really Don't Know How to Compute!" - Gerald Sussman (2011)
**Speaker:** Gerald Sussman | **Duration:** 1:04:19 | **URL:** https://www.youtube.com/watch?v=HB5TrK7A4pI | **Captions:** auto-en | **Visual Dependency:** low | **Schema:** A | **System Regime:** Complex

> **Core Thesis:** The real problem for computer engineers is evolvability, not correctness, and flexible systems may need a new architecture: propagators whose cells monotonically accumulate information with its provenance, instead of rigid expression trees.

## Visual Map (Parts -> Connections -> Pattern)
```mermaid
flowchart TD
    A["Habits formed in the scarcity era of the IBM 650"] -->|"are now obsolete"| B["Computation and memory are cheap while programmers are costly"]
    B --> C["Real problem is evolvability not correctness"]
    C -->|"early decisions spread everywhere"| D["Systems program themselves into holes"]
    D -->|"first fix"| E["Generic operators extended at run time"]
    E -->|"costs"| F["Proofs of correctness become very hard"]
    D -->|"radical fix"| G["Propagators with named cells and autonomous machines"]
    G --> H["Cells merge information monotonically"]
    H --> I["Premises record provenance of every value"]
    I --> J["Truth maintenance keeps locally consistent world views"]
    J --> K["Dependency directed backtracking prunes bad premises"]
    G --> L["Redundancy and degeneracy give resilience"]
    K -->|"feeds back"| C
```

| Conventional Assumption | First-Principles Reality | Concrete Story / Proof Anchor |
| :--- | :--- | :--- |
| Programmers must economize on operations and memory. | Memory and computing are free in practice. Minimizing latency matters, and the real cost is programmer time. | The 1961 IBM 650 cost half a million dollars and held about 10 kilobytes. The same money now buys 50,000 PCs with a gigabyte each. [05:25] |
| Correctness is the central problem, so prove everything before you write the program. | Most things do not have to work perfectly. The problem is that code cannot be modified for uses the designer never intended. | Google can make a mistake and it does not matter, as long as the next answer is right or reasonable. [07:41] |
| A program computes values and each cell or variable holds one answer. | A cell can hold accumulating information about a value, and every new fact can tighten the others. | The barometer building-height example narrows an interval to 41.163 to 47.24 and sends the news back to the measurements. [45:28] |
| When data conflicts, the system must be made consistent or it falls apart. | A system can keep locally consistent world views and tolerate contradictions, as a mind does. | Two barometer measurements contradict each other, and both world views are kept apart. [54:44] |
| A derivative needs symbolic algebra or a special tool. | A generic extension of the primitive operations gives the chain rule automatically and numerically. | Numbers of the form x plus dx pass through all primitives, and the derivative of a sum of cosine and square comes out as two x minus sine x. [16:50] |

## Core Mechanics & Invariants
- **Scarcity assumptions are obsolete:** In 1961 the IBM 650 at Columbia cost half a million dollars, had 2000 words of 10 decimal digits on a drum, and had a 12.5 millisecond access time. [04:40] The same money now buys 50,000 PCs, each with a gigabyte of RAM, which is 10 to the fourth times as much memory and about a million times faster. [05:25]
- **What still matters:** It is no longer necessary to minimize operations or memory, but it is very important to minimize latency. [06:10] The speaker puts the real cost of computation in the cost of programmers. [06:56]
- **The problem is programming into holes:** Early decisions spread their consequences over the whole system, so later changes touch a very large amount of stuff. [09:14] The goal is to organize systems so that the consequences of decisions are cheap to change. [10:00]
- **Latency benchmark from biology:** The viewer sees the nonexistent triangle in about 100 to 200 milliseconds, which is only a few tens of neuron times. The speaker says nobody knows how to write a program with a latency of about 30 or 40 steps for such a complex process. [00:48]
- **Genome as flexible program:** The human genome is about a gigabyte, about the size of the source for Microsoft Windows, and a small change makes a cow instead of a person. [01:34] A salamander with a flipped limb segment grows two new elbows, because neighbors notice a wrong connection and make what is missing. [03:08]
- **Generic operators:** Scheme arithmetic already adds integers, rationals, reals and complex numbers. The speaker wants to extend operations dynamically at run time, for example adding the functions sine and square to get a new function. [11:31] The same extension makes symbolic algebra work, so a program can write a program. [13:02]
- **Gear integrator use case:** A symbolic step computes the polynomial for any step size at the moment it is needed. The result is compiled and run in the same program with fully native efficiency, except at the moment the step size changes. [14:33]
- **Automatic differentiation step by step:** Create hyper real numbers that look like x plus delta x. [15:19] Extend every primitive so that it returns f of x plus the derivative of f at x times dx. Pushing values through gives the derivative, and the chain rule comes instantly and automatically, also numerically at full speed. [16:50] For a function of two variables the derivative is a structure of the two partial derivatives, a row vector. [16:05]
- **Expert circuit analysis:** The expert assumes the capacitors are open circuits for bias, treats the transistor as beta infinite and a follower with a base emitter voltage of 0.7, and then propagates local deductions. [26:09] The stage gain comes out as rc over rtre, within five percent. [27:40]
- **Propagator structure:** Stateful propagators hold fingers on cells. When a propagator knows some cells it deduces another and changes it, and information can move in any direction. [33:01] A cell does not hold a value. It holds a monotonically increasing amount of information about a value, which removes synchronization problems on a parallel machine. [33:47]
- **Wiring diagram instead of expression tree:** An expression is a tree with no names for intermediate places, but a propagator network names every connection. [35:20] Heron's square-root step is wired with cells for x over g and g plus x over g, and the machine contains a copy of itself. [36:53] [37:39]
- **Constraints from directional parts:** An adder built from three directional propagators computes whichever cell is unknown. A resistor is a two-terminal constraint, i times r equals v. [41:35] The sum of currents into the terminals is zero, and the product of current and voltage is the power. [42:21]
- **Barometer arithmetic:** Similar triangles give a building height between 44.54114 and 48.978 feet. [43:56] Dropping the barometer with s equal to one half g t squared gives about 41. [44:42] Combining the measurements gives 41.163 to 47.24 in one cell, and the superintendent's answer of 45 improves the others further. [45:28] [46:15]
- **Provenance by premises:** Values become contingent on named premises such as shadow and time. Premises can only be compared for sameness. [47:47] A cell holds a truth maintenance system, so anything subsumed by another deduction goes away. [51:38]
- **Switching world views:** The speaker kicks out the time measurement, brings it back, or kicks out the shadow measurement, and each choice gives a building height that depends only on the chosen premises. [52:24]
- **Redundant and degenerate:** Redundant means the same thing is computed many times and put into the same place, so one death costs nothing. Degenerate means the same thing is computed by different methods, as with Newton, Lagrange or Hamilton for planets. [61:44] [62:30]

> **Extractor Note:** The caption writes "lebron's equations" for the method the speaker later calls Lagrange's equations, and "gear integrator" and "hyper real numbers" are quoted as heard. The form "f of x plus the derivative of f at x times dx" is my rendering of the spoken words "f of x plus d of f x times dx".

> **Extractor Note:** The shadow interval in the caption is split across two anchors, as "between 54 feet" and then "0.9 and 55.1 feet long". I read it as one interval ending at 55.1 feet and did not rely on the lower bound.

## Failure Modes, Incentives & Boundary Conditions
- **Flexibility costs proofs:** Extensible generic operators let a program written for numbers run on matrices, but proving theorems about it becomes very hard and maybe impossible. The speaker says he can pay correctness, or belief in correctness, for tremendous flexibility. [21:31]
- **Wrong ordering breaks it:** The speaker warns that the program only runs on matrices if he did not make the mistake of commuting something wrong. [21:31]
- **Old stays, new is unproved:** Generic extension does not break the old behavior. The new behavior is simply not proved. [23:02]
- **Tight specs make brittle towers:** If you must prove everything first, you specify parts as tightly as possible and build a big tower, and a small change in the problem makes it all fall over. [22:16]
- **Models are lies:** All the physics and electrical engineering rests on useful lies, such as the transistor model, and the beta infinite assumption might be wrong, in which case the expert backs out. [26:09] [30:43] Galileo's break was to drop friction and then put it back. [31:29]
- **Multiplication needs care:** The speaker says his multiplication propagator is a lie for the slide, because multiplication by zero does not depend on the other argument. [41:35]
- **Inconsistent information is normal:** The speaker says most information in his head is inconsistent and he does not fall apart because he keeps locally consistent subsystems apart. [50:05]
- **Incentive failure in science:** Experiments are judged at p less than 0.05, far more than 20 experiments are run, and only positive ones are published, so most medical articles are wrong. A physicist with p less than 0.05 would be thrown out of the room. [53:12] [53:59]
- **Search stays exponential:** Dependency directed backtracking is much cheaper than chronological backtracking, which would need about 3000 backtracks for the five-floor puzzle. The speaker still says search is always exponential and will eat you if you let it. [57:00]
- **Open implementation question:** Whether a propagator machine expands when all inputs are present, when only one is present, or when the output is wanted is left open, like applicative versus normal order. [38:24]
- **Speculative status:** The speaker does not claim propagators are the right answer, and says they may be completely nonsense. He wants many different ways to think. [40:02] [60:52]
- **Provenance has rules:** Combining provenance needs care, and some rules, such as conditional proof, must delete the assumption from the provenance. [63:16]

> **Extractor Note:** The captions render the medical-research author as "by ionitis" and the neurophysiologist as "jerry letterman", "ledman" and "leftist lab". These are garbled names, and I do not resolve them.

## See the Matrix (3 Questions to Ask in the Wild)
1. When a requirement changes, how many places in the codebase must change because of one early design decision, and could that decision be made extensible without editing existing code?
2. Does each stored value in the system carry where it came from, so a bad input can be traced and removed without recomputing everything that did not depend on it?
3. When two sources disagree, does the system fall over or keep both locally consistent views, and who decides which one to believe?

<details>
<summary><strong>Timestamped Evidence Ledger (Click to expand)</strong></summary>

| # | Time | Claim | Verbatim Transcript Snippet |
| :--- | :--- | :--- | :--- |
| 1 | [00:03] | The speaker opens by saying computing is in real trouble. | "i actually think we're in real trouble that is i think we actually have the foggiest idea how to compute very well" |
| 2 | [06:10] | Operations and memory no longer need minimizing. | "it is no longer necessary to minimize operations it is no longer necessary to worry about" |
| 3 | [09:14] | Early decisions spread through a system and trap it. | "we make decisions early in some process that spread all over our system" |
| 4 | [16:50] | Extending every primitive gives the chain rule automatically. | "you do a generic extension of all your primitive operations and you get the automatic chain rule which is right" |
| 5 | [21:31] | Flexibility is bought by paying with correctness. | "i could pay correctness okay or proofs of correctness or belief in correctness" |
| 6 | [33:47] | Cells hold information about a value, not the value. | "we don't actually put values in these cells we put information about a value in a cell" |
| 7 | [45:28] | New measurements improve the older ones. | "the best thing is that that information propagates back to the measurements" |
| 8 | [55:29] | Provenance allows better backtracking than chronological order. | "unlike chronological backtracking which you would get say by using the sequence monad" |
| 9 | [57:00] | Chronological search on the puzzle would be far more costly. | "this would be 3 000 or something backtracks to investigate this space" |
| 10 | [61:44] | The summary names evolvability as the problem. | "i'm claiming the problem uh facing us as computer engineers is not correctness it's evolvability" |

</details>
