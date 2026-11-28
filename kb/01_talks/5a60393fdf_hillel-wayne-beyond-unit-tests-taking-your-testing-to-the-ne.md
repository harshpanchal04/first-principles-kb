# Hillel Wayne - Beyond Unit Tests: Taking Your Testing to the Next Level - PyCon 2018
**Speaker:** Hillel Wayne | **Duration:** 29:21 | **URL:** https://www.youtube.com/watch?v=MYucYon2-lk | **Captions:** auto-en | **Visual Dependency:** low | **Schema:** A | **System Regime:** Complicated

> **Core Thesis:** Hand-written example tests cover only the inputs you think of. Generate inputs with property tests, put assertions called contracts inside the code, and combine both so that failures in a whole system point to the module that caused them.

> **Extractor Note:** The captions are auto-generated. The introducer says "hello Wayne" and the speaker says "Hillel". The speaker name here is taken from the title and from "Hillel" in the transcript. The surname is not spelled out in the transcript.

## Visual Map (Parts -> Connections -> Pattern)
```mermaid
flowchart TD
    A["Example tests cover only chosen points"] -->|"leaves gaps"| B["Property tests generate inputs"]
    B -->|"finds edge cases"| C["Integration tests lose localization"]
    C -->|"needs"| D["Contracts as runtime assertions"]
    D -->|"preconditions and postconditions"| E["Errors point to one module"]
    B -->|"drives calls"| E
    E -->|"unit tests pin behavior"| A
```

| Conventional Assumption | First-Principles Reality | Concrete Story / Proof Anchor |
| :--- | :--- | :--- |
| A good set of unit tests makes a function safe. | Hand-written tests cover a few points of the input space. Whole regions and their edge cases stay untested. | The add function with tests for 1 plus 2, 0 plus 0 and a negative input leaves two quadrants of the x and y state space unvisited. [03:55] |
| Code that passes its unit tests and looks defensive is correct. | A property can expose a bug that a human review and a good-looking test list both miss. | The max product function from a careful friend passes its unit tests. The property "max product is at least the product of any pair" fails on negative numbers, where negative one times negative one is one but the sorted top two give 0. [10:54] |
| Static types will localize and solve bugs. | Types localize a bug to a function boundary, but they cannot express behavior. | A tail function that returns the empty list type checks, yet it is wrong for the list one, two, three. [15:29] |
| Integration tests are too hard, so write few of them. | Contracts give every module boundary an invariant, so a failing high-level test names a likely culprit. | If F is called by B and breaks F's precondition, the error appears at that call and the bug is probably in B. [22:27] |
| Randomized tests cannot catch regressions. | The library stores every failure it finds and replays it in later runs. | After a fix, the failing add case with inputs one and zero is tried again every run. [07:49] |

## Core Mechanics & Invariants
- **Unit tests are the base layer:** The speaker says to write unit tests first, and the later techniques only help on top of a solid base. Unit tests pin down correct behavior. [02:24]
- **Example testing leaves state space uncovered:** An add function has a two-axis input space. Tests at 1 and 2, the origin, and 1 and 0 cover a small part of it. A clamp function has a 3D space, and the state space of left pad is not even known. [03:55]
- **Property based testing, step by step:** Pick an invariant, such as "zero is the identity of addition". Write it as a normal test and add the `given` decorator with a strategy, here integers. The tool turns one test into a template and generates many inputs. [05:29]
- **What the generator tries:** About 100 tests run but pytest shows one dot. Logging shows small numbers, huge negatives and other pathological inputs. A string strategy tries Chinese characters, Unicode and 10000 non-breaking spaces. [06:16]
- **Failure output includes the input:** For the commutativity property, a plus b equals b plus a, two strategies are used. The failure shows a is 0 and b is 1 and the function returns different values on each side. [07:03]
- **Regression handling:** The library caches every failure it finds and tries it in all future runs. A fixed example can also be added so it runs every time. [07:49]
- **Max product worked example:** For a list the result is the largest product of two elements. For the list with 2, 5 and others, the right result is 10. The defensive implementation checks length, sorts and multiplies the top two. [08:36]
- **Constraining strategies:** An empty list fails at once and is not a valid input. Adding `min_size` of 2 to the strategy fixes that. The property "max product is greater than or equal to the product of the first two numbers" then finds the negative number bug. [10:08]
- **Static types localize but do not specify:** The type checker reports a wrong return type at the function, and a wrong argument at the call site. Types give structure, not behavior. [13:10]
- **Contracts as runtime asserts:** The same type checks are rewritten as `assert` on inputs and on the output. A tail postcondition is "first element added to the output equals L". A precondition is `len(L) > 0`, because the tail of an empty list is not defined. Design by contract embeds assertions that must be true, and a false one crashes the program. [16:15]
- **Library form:** The contracts library by Rob King offers a require decorator for preconditions and an ensure decorator for postconditions. The functions get the arguments, and ensure also gets the output. [19:22]
- **Full specification plus property test:** With the tail contracts in place, the property test only needs to call tail with lists of at least length one. Any deviation triggers a contract error. [20:08]
- **Slow contracts are fine:** Contracts are meant for testing and development, so a brute-force check over all index pairs can be the ensure clause for max product, with a fast implementation underneath. [20:54]
- **Chain localization:** A calls B and checks B's requirements, B returns and its postconditions run, then B calls C and F. The contracts form a large set of invariants, and each error lands where it is caused. [22:27]
- **Extensions:** Class invariants cover objects with state, such as a bank account with no overdrafts after a public method. Stateful or model-driven testing in the hypothesis library chooses both which functions to call and the inputs, the ordering and the number of steps. [24:45]

> **Extractor Note:** "David MacGyver" and "Rob King" are names as heard in the auto-captions. They may be mis-transcribed. The library names "hypothesis" and "contracts" are given on the closing slide, whose text the transcript does not show.

## Failure Modes, Incentives & Boundary Conditions
- **Hand-picked examples miss quadrants:** Even a simple function leaves large regions of inputs unchecked, and the writer may not think of the edge cases of something like left pad. [03:55]
- **Human review is unreliable:** Only about half the room felt confident that the max product code and tests were correct. The speaker says that humans do not see everything. [09:21]
- **Invalid inputs make a property fail for the wrong reason:** An empty list fails the max product property at once. The strategy needs a bound such as a minimum size. [10:08]
- **Integration tests hide the source of an error:** With many modules calling many modules, a broken property gives no hint whether the bug is in A or B. This is why testers write few integration tests and many unit tests. [11:39]
- **Types cannot express behavior:** Types exist as a system separate from the code, and in almost every language outside niche research languages they cannot say what a function does. [13:57]
- **Full specification is not always possible:** It works for pure functions. Mutation, global state and third-party systems make it harder. Partial specification still gives real value. [21:40]
- **Localization is probable, not certain:** If B returns a wrong value to A, the speaker says the bug is probably in how B combined the data from C and F. It is very unlikely to be in D or E. [23:12]
- **Obscure tooling and poor libraries:** Contracts are mostly used in avionics, critical systems, defense and academia. The speaker says this obscurity leads to poor libraries, and most Python contract libraries only do runtime type checking. [18:35]
- **Not a replacement for tests:** The talk says it goes beyond unit tests and does not replace them. [28:37]

## See the Matrix (3 Questions to Ask in the Wild)
1. For the most critical function in this codebase, can I name an invariant such as an identity or a round trip that holds for every input, and is a generated test checking it?
2. When an integration test fails here, how many modules must a person read before finding the cause, and do the module boundaries have any assertions that would narrow it?
3. Do the existing tests sweep only inputs that a human chose, and which input regions, such as negative numbers or empty values, have no test at all?

<details>
<summary><strong>Timestamped Evidence Ledger (Click to expand)</strong></summary>

| # | Time | Claim | Verbatim Transcript Snippet |
| :--- | :--- | :--- | :--- |
| 1 | [03:10] | Example tests are written by hand, one by one, though the computer runs them. | "all this counts as what we call Auto manual testing or example testing because you are by hand writing every single test that the computer is automatically running" |
| 2 | [05:29] | The property in the first generative test is that zero is the identity of addition. | "that's are invariant that's our property that zero is the identity of addition" |
| 3 | [07:49] | Failures found by the library are kept and replayed. | "will cache every single failure it finds and try them in all future runs" |
| 4 | [08:36] | Unit tests fix correct behavior and property tests search the rest of the input space for wrong behavior. | "the property test sweep our entire state space for the wrong behavior" |
| 5 | [10:54] | The max product property fails because the code ignored negative numbers. | "we did not at all factor in for negative numbers and remember multiplying two negative numbers gives you a positive number" |
| 6 | [13:57] | Static types give structure but no behavior. | "you can't do all that much with types you can specify some structure but you can't do any behavior" |
| 7 | [16:15] | The tail postcondition is that the head plus the tail rebuilds the original list. | "if I take the tail of an element and add that to the element we cut off we get back our original list" |
| 8 | [20:54] | Contracts are for testing and development, so they may be slow. | "contracts are usually designed for testing and development not run time so they're allowed to be very slow" |
| 9 | [22:27] | Contracts across a call chain localize each error to where it is caused. | "any error is now localized to where it's caused to" |
| 10 | [24:45] | Stateful testing lets the tool choose inputs, order and number of steps. | "it's allowed to choose both the inputs the ordering and the number of steps" |

</details>
