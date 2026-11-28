# 10 Software over time: compatibility, intent and evolvability

## Pillar System Map

```mermaid
flowchart TD
    A["Long lived software with many users"] -->|"raises the cost of every edit"| B["No change is minor"]
    B -->|"makes trust the asset"| C["Compatibility is the platform asset"]
    C -->|"is judged against"| D["Contracts decide which changes are legal"]
    C -->|"is kept by"| E["Old interpretation wins first"]
    E -->|"but early choices"| F["Decisions harden like concrete"]
    F -->|"create the need for"| G["Cheap to change structure"]
    A -->|"outlives its authors so"| H["Intent is lost"]
    H -->|"is repaired by"| I["Narrative and comments carry the why"]
    A -->|"over time adds"| J["Complexity and bad code pile up"]
    J -->|"makes users"| K["Reject changes they must relearn"]
    I -->|"lets later maintainers"| D
    G -->|"is paid for with"| L["Fewer proofs of correctness"]
```

Read the map from the top: a long-lived system makes every change costly, compatibility and recorded intent are the two things that keep it changeable, and growing complexity and relearning cost push back on every change.

## Prerequisites & Learning Objectives

Finish first: [Simplicity as fewer interactions: coupling and composition](05_simplicity-coupling-and-composition.md). This chapter assumes you already think of a system as a set of interactions, because the cost of changing software over time is the cost of the interactions a change touches.

- After this chapter you can explain why a platform with millions of users treats doing nothing as a valid engineering decision.
- After this chapter you can state a narrow contract and test it against four principles before you ship it.
- After this chapter you can describe the technique of preferring the old interpretation, and say what it costs.
- After this chapter you can name the ways intent is lost between maintainer generations and the artifact that keeps it.
- After this chapter you can say what flexibility costs, and why one talk accepts that cost and another refuses it.
- After this chapter you can judge a proposed "small fix" by the callers, the contracts and the relearning cost it touches.

## Bedrock Axioms & Progressive Mental Architecture

**Axiom 1. In long-lived software, the ability to keep old code working is the asset, so no change is minor.**
Goetz states that the rational answer to costly change is fewer, bigger changes: "more eggs in fewer baskets" ([Brian Goetz - Stewardship: the Sobering Parts](../01_talks/78d2514fad_brian-goetz-stewardship-the-sobering-parts.md) [14:37]).
The value of the platform rests on a collective discipline of not breaking, and one exception invites more ([Brian Goetz - Stewardship: the Sobering Parts](../01_talks/78d2514fad_brian-goetz-stewardship-the-sobering-parts.md) [27:03]).
A local view hides global breakage: autoboxing looked harmless in one file, but across the code base call sites that resolved uniquely became ambiguous ([Brian Goetz - Stewardship: the Sobering Parts](../01_talks/78d2514fad_brian-goetz-stewardship-the-sobering-parts.md) [23:56]).
This is the base. The later axioms explain how to act under it.

**Axiom 2. A change is only judged correctly against a contract, and a narrow contract is only fair if it can be checked and does not break existing code.**
Carruth separates the symptom (undefined behavior) from the disease (a programming error nobody detected) ([CppCon 2016: Chandler Carruth “Garbage In, Garbage Out: Arguing about Undefined Behavior..."](../01_talks/e2d918fc17_cppcon-2016-chandler-carruth-garbage-in-garbage-out-arguing.md) [11:34]).
His four principles for a narrow contract are checkable, valuable, easily explained and compatible with existing code ([CppCon 2016: Chandler Carruth “Garbage In, Garbage Out: Arguing about Undefined Behavior..."](../01_talks/e2d918fc17_cppcon-2016-chandler-carruth-garbage-in-garbage-out-arguing.md) [21:32]), and the last says existing software must keep working ([CppCon 2016: Chandler Carruth “Garbage In, Garbage Out: Arguing about Undefined Behavior..."](../01_talks/e2d918fc17_cppcon-2016-chandler-carruth-garbage-in-garbage-out-arguing.md) [23:50]).
This rests on Axiom 1: "compatible with existing code" is Axiom 1 written as a rule for contracts.
A violation that no tool checks stays latent, and the code works for years until infrastructure changes ([CppCon 2016: Chandler Carruth “Garbage In, Garbage Out: Arguing about Undefined Behavior..."](../01_talks/e2d918fc17_cppcon-2016-chandler-carruth-garbage-in-garbage-out-arguing.md) [13:53]).

**Axiom 3. Compatibility is kept by giving old programs priority and by reusing idioms users already hold, and each decision narrows later options.**
Goetz's trick has two steps: give meaning to programs that had none, then make every interacting feature prefer the old interpretation ([Brian Goetz - Stewardship: the Sobering Parts](../01_talks/78d2514fad_brian-goetz-stewardship-the-sobering-parts.md) [25:30]).
Reusing an idiom that libraries already used gave "a very rare kind of compatibility" with a feature that did not exist yet ([Brian Goetz - Stewardship: the Sobering Parts](../01_talks/78d2514fad_brian-goetz-stewardship-the-sobering-parts.md) [34:52]).
The cost is that reality hardens like concrete: before an action there are many paths, after it few ([Brian Goetz - Stewardship: the Sobering Parts](../01_talks/78d2514fad_brian-goetz-stewardship-the-sobering-parts.md) [37:09]).
A version number is a weak form of this promise. Armstrong argues it cannot guarantee that a client and server work together, and a checksum of the code can ([Computer Science - A Guide for the Perplexed • Joe Armstrong • GOTO 2018](../01_talks/0e9de94b69_computer-science-a-guide-for-the-perplexed-joe-armstrong-got.md) [39:00]).

**Axiom 4. If decisions harden, the real engineering goal is to make early decisions cheap to change, and that costs something.**
Sussman names evolvability, not correctness, as the problem facing computer engineers (["We Really Don't Know How to Compute!" - Gerald Sussman (2011)](../01_talks/84a34b456f_we-really-don-t-know-how-to-compute-gerald-sussman-2011.md) [61:44]).
Early decisions spread all over a system, so later changes touch a very large amount of it (["We Really Don't Know How to Compute!" - Gerald Sussman (2011)](../01_talks/84a34b456f_we-really-don-t-know-how-to-compute-gerald-sussman-2011.md) [09:14]).
His fix, generic operators extended at run time, leaves old behavior unbroken and the new behavior unproved (["We Really Don't Know How to Compute!" - Gerald Sussman (2011)](../01_talks/84a34b456f_we-really-don-t-know-how-to-compute-gerald-sussman-2011.md) [23:02]), and he says he can pay correctness or proofs of it for that flexibility (["We Really Don't Know How to Compute!" - Gerald Sussman (2011)](../01_talks/84a34b456f_we-really-don-t-know-how-to-compute-gerald-sussman-2011.md) [21:31]).
This rests on Axiom 3: hardening is the problem, cheap change is the answer.

**Axiom 5. Code outlives its authors, and intent does not live in the code, so it must be recorded as narrative.**
Cantrill's case: a man page formatter outlived its author, and a later engineer found it easier to rewrite it than to decode it ([Monktoberfest 2016: Bryan Cantrill - Oral Tradition in Software Engineering](../01_talks/e771c95e73_monktoberfest-2016-bryan-cantrill-oral-tradition-in-software.md) [34:50]).
Unexplained code is often code its authors did not understand ([Monktoberfest 2016: Bryan Cantrill - Oral Tradition in Software Engineering](../01_talks/e771c95e73_monktoberfest-2016-bryan-cantrill-oral-tradition-in-software.md) [36:24]).
Comments are the carrier: they live with the code and do not change its correctness, so they hold the why for free ([Monktoberfest 2016: Bryan Cantrill - Oral Tradition in Software Engineering](../01_talks/e771c95e73_monktoberfest-2016-bryan-cantrill-oral-tradition-in-software.md) [43:21]).
Axiom 5 completes Axiom 2: a contract can only be kept by people who know what it was.

**Axiom 6. Over time complexity accumulates, understanding is the limit on system size, and users reject changes that cost them relearning.**
Armstrong says complexity grows because new code is built on old code and bad code contaminates good ([Joe Armstrong - Keynote: The Forgotten Ideas in Computer Science - Code BEAM SF 2018](../01_talks/13e23c7caf_joe-armstrong-keynote-the-forgotten-ideas-in-computer-scienc.md) [40:49]), and that bad software crowds out good because maintaining correct software earns nothing ([Computer Science - A Guide for the Perplexed • Joe Armstrong • GOTO 2018](../01_talks/0e9de94b69_computer-science-a-guide-for-the-perplexed-joe-armstrong-got.md) [49:54]).
A system that no single person understands should probably not be built; at Ericsson no hand rose when the managing director asked ([Joe Armstrong - Keynote: The Forgotten Ideas in Computer Science - Code BEAM SF 2018](../01_talks/13e23c7caf_joe-armstrong-keynote-the-forgotten-ideas-in-computer-scienc.md) [22:50]).
On the user side, a small interface change can cost so much to learn that it never pays back: 24 years to break even in his example ([Computer Science - A Guide for the Perplexed • Joe Armstrong • GOTO 2018](../01_talks/0e9de94b69_computer-science-a-guide-for-the-perplexed-joe-armstrong-got.md) [57:06]).
This closes the loop on Axiom 1: user relearning cost is part of why compatibility is valued.

> **Synthesis Note:** The six axioms form one chain that none of the talks states in full. Cost of change (1) is managed by contracts (2) and old-first priority (3). Hardening (3) forces a design for cheap change (4). Both depend on people knowing the intent (5), and accumulation and relearning (6) are the pressure that keeps the whole cycle running.

## Genuine Tensions, Regime Boundaries & Broken Binaries

**Tension 1: do nothing, or extend freely.**
Goetz says that when the right answer is unknown, do not do the wrong thing ([Brian Goetz - Stewardship: the Sobering Parts](../01_talks/78d2514fad_brian-goetz-stewardship-the-sobering-parts.md) [35:38]).
Sussman wants to extend operations at run time and accepts that the extension is unproved (["We Really Don't Know How to Compute!" - Gerald Sussman (2011)](../01_talks/84a34b456f_we-really-don-t-know-how-to-compute-gerald-sussman-2011.md) [23:02]).
They disagree on what the scarce resource is. For Goetz it is user trust across millions of users. For Sussman it is programmer time (["We Really Don't Know How to Compute!" - Gerald Sussman (2011)](../01_talks/84a34b456f_we-really-don-t-know-how-to-compute-gerald-sussman-2011.md) [06:56]).

**Tension 2: wide or narrow contract.**
Carruth argues a wide contract can hide bugs for good: Google found that defining signed overflow would leave hundreds of arithmetic errors as bugs forever, with no way to find them ([CppCon 2016: Chandler Carruth “Garbage In, Garbage Out: Arguing about Undefined Behavior..."](../01_talks/e2d918fc17_cppcon-2016-chandler-carruth-garbage-in-garbage-out-arguing.md) [37:41]).
The opposing instinct is to define everything so every input has a result. Carruth rejects it because the definition picks a winner among platforms ([CppCon 2016: Chandler Carruth “Garbage In, Garbage Out: Arguing about Undefined Behavior..."](../01_talks/e2d918fc17_cppcon-2016-chandler-carruth-garbage-in-garbage-out-arguing.md) [16:11]).

**Tension 3: honor the original intent, or question it.**
Cantrill says young engineers want to abide by the intent of older engineers when it is told to them, and also that original intent can be wrong ([Monktoberfest 2016: Bryan Cantrill - Oral Tradition in Software Engineering](../01_talks/e771c95e73_monktoberfest-2016-bryan-cantrill-oral-tradition-in-software.md) [39:30]).
Goetz shows a similar two-sided fact on his own platform: the identity-based equality of autoboxed values was chosen because it seemed compatible, and its authors now regret it ([Brian Goetz - Stewardship: the Sobering Parts](../01_talks/78d2514fad_brian-goetz-stewardship-the-sobering-parts.md) [58:42]).

**Tension 4: wait for hardware, or change the platform.**
Armstrong says hardware gives the biggest gain, so you can wait ([Joe Armstrong - Keynote: The Forgotten Ideas in Computer Science - Code BEAM SF 2018](../01_talks/13e23c7caf_joe-armstrong-keynote-the-forgotten-ideas-in-computer-scienc.md) [30:40]).
Goetz says that hardware shifts, such as a cache miss costing hundreds of cycles, make old data layouts non-optimal and the platform must change ([Brian Goetz - Stewardship: the Sobering Parts](../01_talks/78d2514fad_brian-goetz-stewardship-the-sobering-parts.md) [46:22]).

> **Synthesis Note:** The two views may differ on which cost grows. Armstrong's speed arithmetic is about raw throughput. Goetz's is about the shape of memory access. The cards do not compare them directly. Not established by these sources.

**Regime boundaries.** The cards label Goetz, Cantrill and Sussman as Complex, Carruth as Complicated, and the two Armstrong talks as Multi-regime (the Armstrong label is the card extractor's inference, not the speaker's).
- Compatibility-first, few-big-changes (Goetz) wins where users are many and you cannot see their code. This is the Complex regime the card names. Its stated limit is that hardware and other forces still push for change, so doing nothing is only right while the answer is unknown.
- Narrow, checkable contracts (Carruth) win in the Complicated regime, where a tool can check the violation and experts can analyse the cost. They fail when no check exists, since the violation stays latent.
- Run-time extension (Sussman) wins where a rare wrong answer is cheap: Google can make a mistake and it does not matter if the next answer is right (["We Really Don't Know How to Compute!" - Gerald Sussman (2011)](../01_talks/84a34b456f_we-really-don-t-know-how-to-compute-gerald-sussman-2011.md) [07:41]). It fails where proofs are needed.
- Narrative intent (Cantrill) wins wherever the code outlives its authors. The card notes the talk gives no data on how often comments reduce rewrite cost, so this is an argument from stories.

**Broken binaries.**
- *Compatibility versus new capability.* Goetz's functional interface reused an existing idiom, so old libraries were lambda-ready and no churn between two styles followed ([Brian Goetz - Stewardship: the Sobering Parts](../01_talks/78d2514fad_brian-goetz-stewardship-the-sobering-parts.md) [34:52]).

> **Synthesis Note:** The binary "keep the old or build the new" is false whenever the new feature can be formalized from an old idiom. The test is whether such an idiom exists, which is the second question in the Goetz card.

- *Abstraction versus performance.* Goetz says the platform must stop forcing developers to choose ([Brian Goetz - Stewardship: the Sobering Parts](../01_talks/78d2514fad_brian-goetz-stewardship-the-sobering-parts.md) [49:27]).
- *Defined versus broken.* A defined result can still be wrong: Carruth's GCC routine used only unsigned arithmetic and still had a memory safety error ([CppCon 2016: Chandler Carruth “Garbage In, Garbage Out: Arguing about Undefined Behavior..."](../01_talks/e2d918fc17_cppcon-2016-chandler-carruth-garbage-in-garbage-out-arguing.md) [36:10]).

> **Synthesis Note:** "Define everything for safety, or leave it undefined for speed" is a false trade. A checkable narrow contract gives tools a way to report the error, which gives safety without defining a wrong result. This is our reading of Carruth's checkability principle.

## Worked Example + Counterexample

**Worked example: adding lambdas to a platform with a huge installed base.** The steps use the facts in the Goetz card.

1. *Start from Axiom 1.* With millions of users there is no minor change and nothing is obvious ([Brian Goetz - Stewardship: the Sobering Parts](../01_talks/78d2514fad_brian-goetz-stewardship-the-sobering-parts.md) [24:44]). The obvious design is a native function type, as other typed languages have.
2. *Test the obvious design.* The JVM has no native function type, so one would have to be invented ([Brian Goetz - Stewardship: the Sobering Parts](../01_talks/78d2514fad_brian-goetz-stewardship-the-sobering-parts.md) [31:01]).
3. *Look for an existing idiom (Axiom 3).* The one-method-interface idiom was already in libraries. Naming it a functional interface meant old libraries were lambda-ready ([Brian Goetz - Stewardship: the Sobering Parts](../01_talks/78d2514fad_brian-goetz-stewardship-the-sobering-parts.md) [34:52]).
4. *Spend the complexity budget where it pays.* The work moved to the interaction between type inference and overload selection ([Brian Goetz - Stewardship: the Sobering Parts](../01_talks/78d2514fad_brian-goetz-stewardship-the-sobering-parts.md) [32:33]).
5. *Keep old code first (Axiom 3, with Axiom 2 as the contract).* Java 8 inheritance rules were designed so any code that worked before works the same after ([Brian Goetz - Stewardship: the Sobering Parts](../01_talks/78d2514fad_brian-goetz-stewardship-the-sobering-parts.md) [25:30]).
6. *Leave doors open (Axiom 4 in small form).* The team disclaimed any meaning for the identity of the result of a lambda conversion ([Brian Goetz - Stewardship: the Sobering Parts](../01_talks/78d2514fad_brian-goetz-stewardship-the-sobering-parts.md) [37:09]).

> **Synthesis Note:** Step 6 is where Axiom 4 meets Axiom 3. A promise you do not make is a decision you do not have to carry. Goetz states the door-leaving fact. Linking it to Sussman's cheap-to-change goal is our inference.

For Axiom 5, a maintainer a decade later needs the reason for steps 3 to 6. Cantrill's argument is that a source base holds narratives of struggle, conflict and rewrite that transmit its values ([Monktoberfest 2016: Bryan Cantrill - Oral Tradition in Software Engineering](../01_talks/e771c95e73_monktoberfest-2016-bryan-cantrill-oral-tradition-in-software.md) [31:44]), and the code alone does not carry them.

**Counterexample: the same reasoning picked the wrong default.**
Autoboxing defined equality by identity because it "seemed like the compatible thing to do at the time." The people involved now agree value equality would have been better, and they had painted themselves into a corner ([Brian Goetz - Stewardship: the Sobering Parts](../01_talks/78d2514fad_brian-goetz-stewardship-the-sobering-parts.md) [58:42]).
Why the method failed: "choose the compatible option" assumes compatibility tells you which option is right. It only tells you which option does not break old code. Where more than one option looks compatible, compatibility cannot choose, and the first choice then hardens ([Brian Goetz - Stewardship: the Sobering Parts](../01_talks/78d2514fad_brian-goetz-stewardship-the-sobering-parts.md) [37:09]).
A second boundary comes from Cantrill. Preserving original intent is not always right: he held that a missing logical xor was a mistake, and the designer's reply gave a reason, that both sides must be evaluated for xor ([Monktoberfest 2016: Bryan Cantrill - Oral Tradition in Software Engineering](../01_talks/e771c95e73_monktoberfest-2016-bryan-cantrill-oral-tradition-in-software.md) [38:45]). He draws two lessons from the exchange: original intent can be wrong, and people care about it ([Monktoberfest 2016: Bryan Cantrill - Oral Tradition in Software Engineering](../01_talks/e771c95e73_monktoberfest-2016-bryan-cantrill-oral-tradition-in-software.md) [39:30]).
Recorded intent lets you check a decision. It does not make the decision correct.

## Prediction & Applied Drills

**D1 (prediction).** A library team adds an implicit conversion between two types to make a common call easier to write. One method already has two overloads that accept either type. Predict what happens to call sites in code that you do not own, and say which compatibility form (binary, source or behavioral) is hit first.

**D2 (prediction).** A team defines the result of an operation that used to be a contract violation, so that every input now gives a defined answer. The team ships it and its normal tests pass. Predict what happens to the bugs the old violation would have exposed, and what happens to the speed of the operation on a platform whose hardware behaves differently from the platform chosen as the model.

**D3 (prediction).** A maintainer who joined after the original author left finds a routine that is hard to read and has no comment about why it exists. Predict the two most likely choices the maintainer makes, and what each choice costs the next maintainer.

**D4 (applied).** Pick one public interface in a system you work on, such as an API, a table schema or a file format. List its callers, and for each proposed change to it, mark whether the change is binary, source or behavioral. Redesign one change so that old callers keep the old interpretation first, and write down which later options your redesign closes.

**D5 (applied).** Choose one narrow contract in a codebase, such as a documented "must not be null" parameter. Test it against the four principles: checkable, valuable, easily explained and compatible with existing code. State which tool or runtime check would fire on a violation. If none would, redesign the contract or the tooling so that the violation becomes visible.

**D6 (applied).** Audit one module that only one person on your team can explain. Write the comments or design note that a maintainer would need after that person leaves, including the reason for the design and the alternatives that were tried. Then identify one early decision in the module that touches many other places, and propose how to make it cheaper to change, naming what you would give up in proofs or tests.
