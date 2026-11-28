# CppCon 2016: Chandler Carruth “Garbage In, Garbage Out: Arguing about Undefined Behavior..."
**Speaker:** Chandler Carruth | **Duration:** 57:39 | **URL:** https://www.youtube.com/watch?v=yG1OZ69H_-o | **Captions:** auto-en | **Visual Dependency:** low | **Schema:** A | **System Regime:** Complicated

> **Core Thesis:** Undefined behavior is only a symptom of an undetected programming error; a language should give a feature a narrow contract only when it is checkable, valuable, easily explained and compatible with existing code.

> **Extractor Note:** The auto-captions render the speaker's surname as "Chandler Ruth" and the compiler project as "LVM". The title gives Carruth. The Speaker field follows the title.

## Visual Map (Parts -> Connections -> Pattern)
```mermaid
flowchart TD
    A["Programming error nobody detected"] -->|"surfaces as"| B["Undefined behavior symptom"]
    B -->|"stays hidden"| C["Latent bug and user anger"]
    C -->|"fuels"| D["Argument about nasal demons"]
    D -->|"demands"| E["Define all behavior"]
    E -->|"pessimizes other platforms"| F["Judge each feature by contract"]
    F -->|"checkable tools expose"| A
```

| Conventional Assumption | First-Principles Reality | Concrete Story / Proof Anchor |
| :--- | :--- | :--- |
| Undefined behavior is the problem, so the fix is to define all of it. | The problem is the programming error. Undefined behavior is the symptom. A fully defined language cannot be built, and one platform's definition costs the others. | A graph routine that only works on acyclic graphs. With a cycle it can crash, throw or run forever. Detecting this needs memory and operations the program does not use now [09:15] |
| A wide contract is always the safer choice because every input gets a defined result. | A defined result can still be a wrong result, and it removes the ability to call the input a bug. | The GCC allocation routine from SPEC. It used only unsigned arithmetic, zero minus one wrapped to a huge number, and the code made a memory safety error [36:10] |
| Unsigned is the careful choice for an integer index. | A narrow signed contract lets the compiler fold the index into a 64-bit addressing mode. Unsigned must keep 32-bit wrap. | A bzip2 comparison loop got over twice as many instructions with unsigned values [43:57] |
| A narrow contract is justified because the standard says so. | A narrow contract is justified only if it passes four principles. The memcpy null rule passes none of them. | Two null pointers and a zero size passed to memcpy. No implementation misbehaved, and the rule gave no value [54:50] |
| If code passed every test on every platform, it is correct. | Without checking tools, the tests were no evidence about a contract violation. The violation stays latent until infrastructure changes. | A programmer's code works for five years, then something changes and it breaks [13:53] |

## Core Mechanics & Invariants
- **UB is a symptom, not the disease:** The speaker compares undefined behavior to a headache. Treating the symptom is not enough. The underlying issue is a programming error that was not detected [11:34]
- **Contract framing replaces the argument:** A language feature used out of contract has a narrow contract. The standard library has used the terms wide contract and narrow contract for decades. The speaker wants the same terms for language features [12:20]
- **Calling a function with null is the contract model in small form:** Dereferencing a null pointer is like calling an API out of contract. The programmer deserves what they get. Programming errors give incorrect programs, and behavior cannot be defined for all incorrect programs [07:42]
- **Why undetected errors cannot be removed:** A graph walk needs a stack and a visited set to find a cycle. A regular expression is probably checkable. An extended regular expression with a stack is a pushdown automaton. That is close to needing a Turing machine to decide whether it halts [10:48]
- **Latent versus manifest:** The standards committee, implementers and library vendors left contract violations latent. They should be made manifest, so developers can see them [13:53]
- **Wide contract needs a check on every input:** For a wide contract, the implementation must check every possible erroneous input without unacceptable cost. A language feature has the same problem. It must detect every misuse and produce a defined error [20:00]
- **Principle 1, checkable:** A narrow contract needs some mechanism to check for the error. It may not work for all users or all platforms. With a check, users disagree up front and not later as anger [21:32]
- **Principle 2, significant value:** Some group of users must benefit. Optimization is one reason. Bug finding and simplification are also good reasons [22:18]
- **Principle 3, easily explained:** There must be a rational mental model for users. A model that contradicts the contract leaves users lost [23:04]
- **Principle 4, existing code:** A narrow contract cannot make a widely used code pattern a bug. Existing software must keep working [23:50]
- **Unsigned shift by 33:** A value of one shifted left by 33 in a 32-bit unsigned integer is undefined. PowerPC, x86 and ARM implement an oversized shift differently. WebAssembly defines it, and an unknown-count shift costs twice the hardware cost [25:21]
- **Signed left shift model:** Signed left shift should be shorthand for signed multiplication by a power of two. Negative one shifted by 31 and a value of negative two shifted by 30 break this model, because the shift is undefined and the multiply is fine [31:30]
- **Index promotion in bzip2:** With a signed 32-bit index, the compiler knows it does not wrap. It promotes the index to a 64-bit operand and folds the plus one into the address. The semantic change is legal only because the type is signed with a narrow contract [48:38]
- **Android and checked arithmetic:** Android released a version with signed integer overflow checking in many packages. The team looked at performance and security risk and called it a clear win [38:27]

## Failure Modes, Incentives & Boundary Conditions
- **Defining all behavior picks a winner:** If the committee defines behavior as it works on x86 64-bit, the ARM colleagues are unhappy. A definition good on one platform makes another platform slower, with no benefit to its users [16:11]
- **Pay for what you use:** C++ should make users pay only for what they use. A defined behavior that slows one platform's users undermines this strength [16:57]
- **Constraining the damage does not work as a goal:** Narrowing what undefined behavior may do misses the point. The real question is the semantic contract. Different users want different out-of-contract behavior. One group wants an immediate stop, and another group says a stopped program means a plane falls out of the sky [18:28]
- **Wide contracts hide intent:** If users expect a feature to work in a certain way, a wide contract gives them some defined result they did not expect. It removes the ability to say that the input is a programming error [20:46]
- **Implementation defined is not a substitute:** If the oversized shift were implementation defined, vendors could not tell users the code is a bug, because users could say they rely on one implementation. Undefined behavior lets the vendor say the contract is narrow [26:53]
- **Committee error on shift:** The committee debated signed shift for hours and still got it wrong. The speaker says they looked at one top example and asked whether it should be well defined. They did not ask what the contract is and how to explain it [32:16]
- **Unsigned arithmetic can hide bugs:** In the GCC routine, no signed type was used. A programmer expected exact integer arithmetic and got modular arithmetic on a modulus they never saw. A narrow contract would let a tool report the error [36:55]
- **Defining signed overflow hides bugs for good:** Google checked its code before defining signed arithmetic. Some places would become correct, but hundreds of arithmetic errors would stay bugs forever with no way to find them [37:41]
- **Right shift of a negative signed value is a bad narrow-ish case:** The result is implementation defined, and the speaker does not know which one. Sign magnitude integers are allowed, so the meaning is unclear. The speaker wants two's complement and a defined arithmetic shift, because cryptographic code uses it very often [53:18]
- **The memcpy history:** A platform annotated its header, nobody noticed, and later compilers read the annotation. Some inserted a trap. Others deleted every null check further down the code [55:36]
- **Delayed feedback and tone:** The speaker says arguing means losing. Give a constructive suggestion only when someone asks how to avoid a problem, such as using a signed integer to fix a performance problem [50:14]

> **Extractor Note:** The speaker names memcpy as "mim copy" in the captions. The Extractor Note reading of this term as memcpy follows the context of null pointers and a zero size passed to a copy routine.

## See the Matrix (3 Questions to Ask in the Wild)
1. For each narrow contract in this codebase or API, which tool or runtime check would actually fire when a caller violates it?
2. When a team asks to define the behavior of an operation, which platforms or users would pay a cost for that definition, and what do they gain?
3. If users report that a rule is a bug in their code, can you explain the rule with one mental model that matches how the feature really behaves?

<details>
<summary><strong>Timestamped Evidence Ledger (Click to expand)</strong></summary>

| # | Time | Claim | Verbatim Transcript Snippet |
| :--- | :--- | :--- | :--- |
| 1 | [11:34] | Undefined behavior is a symptom of an undetected programming error. | "what we're actually talking about when we see UB coming out of this programming error that we failed to detect somehow is a symptom" |
| 2 | [13:53] | Standards bodies and vendors left violations latent instead of visible. | "leaving these things as latent problems rather than making them manifest right rather than making them actually patent problems visible to the developers" |
| 3 | [21:32] | The first principle for a narrow contract is checkability. | "My first kind of dominant principle is it must be checkable." |
| 4 | [26:07] | Defining oversized shifts makes shifts costly on WebAssembly. | "shifting left by a val an unknown value is twice as expensive as it would be on the hardware" |
| 5 | [31:30] | The signed shift contract has a case where the shift is undefined but the multiply is defined. | "But the left hand side is undefined behavior. The right hand side is defined behavior." |
| 6 | [38:27] | Android turned on overflow checking because security was the problem, not arithmetic throughput. | "We aren't we aren't, you know, having really huge problems with our integer arithmetic throughput on the processor." |
| 7 | [43:57] | The unsigned index doubled instruction count in the bzip2 inner loop. | "this actually causes the this interloop of Bzip 2 to have over twice as many instructions as it needs" |
| 8 | [48:38] | The signed to 64-bit promotion is legal only because of the narrow signed contract. | "the semantic the semantic change is legal is because it was signed and it has a narrow contract which says it doesn't wrap" |
| 9 | [54:03] | Portable C++ cannot express an arithmetic right shift. | "It is unacceptable that there is no way in portable conforming C++ code to produce an arithmetic shift write instruction on a processor." |
| 10 | [54:50] | No memcpy implementation fails on null pointers with zero size. | "I am not aware of a single mim copy implementation in the world on any platform on any hardware architecture" |

</details>
