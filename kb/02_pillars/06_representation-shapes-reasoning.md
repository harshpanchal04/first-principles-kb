# 06 How representation and contracts shape what you can reason about

## Pillar System Map

```mermaid
flowchart TD
    A["Choice of representation"] -->|"fixes the set of values"| B["Which states can exist"]
    A -->|"fixes the algebra of operators"| C["Which execution orders are equivalent"]
    A -->|"fixes layout and cost"| D["Which optimizations are possible"]
    H["Width of the contract"] -->|"narrow contract lets tools flag misuse"| E["Errors become visible or inexpressible"]
    H -->|"narrow contract permits rewrites"| D
    B -->|"illegal states cannot be built"| E
    C -->|"associative and idempotent operators"| F["Sequential or parallel chosen late"]
    D -->|"identity cost and layout"| G["Hardware cost of the abstraction"]
    E -->|"early decisions harden"| I["Cost of later change"]
    F -->|"keeps doors open"| I
    I -->|"pushes the next design choice"| A
```

Read the map from the top: a representation or a contract decides what can exist, what is equivalent and what can be optimized, and those three decide how expensive later change becomes.

## Prerequisites & Learning Objectives

**Prerequisites.** None. This is a starting pillar.

**Pillars that build on this one.** [State, time and agreement between replicas](03_state-time-and-consistency.md) uses the algebra of operators from this chapter. [Immediate feedback between a change and its effect](07_immediate-feedback-for-creators.md) uses the idea that a checkable contract makes errors visible early.

**Learning objectives.**
- After this chapter you can count the values a type allows and use the count to find an illegal state that the design permits.
- After this chapter you can explain why the same mathematical object, such as a derivative, costs very different amounts under different representations.
- After this chapter you can decide whether a narrow or a wide contract is justified, using four named tests.
- After this chapter you can state which algebraic properties of a combining operator keep a sequential or a parallel strategy open.
- After this chapter you can name where a flexible representation buys evolvability and where it costs proofs.
- After this chapter you can find the cases where a type or an operator property cannot carry a rule.

## Bedrock Axioms & Progressive Mental Architecture

**Axiom 1. A representation is a set of values, and the set is the set of states the system can be in.**
A pair multiplies the number of values of its parts and a choice adds them. Two booleans give 4 values and four Fahrenheit plus four Celsius give 8 [Domain Modeling Made Functional - Scott Wlaschin](../01_talks/d1169a82d4_domain-modeling-made-functional-scott-wlaschin.md) [23:23]. A record of strings and a boolean leaves open which fields are optional, what the constraints are and which fields are linked [Domain Modeling Made Functional - Scott Wlaschin](../01_talks/d1169a82d4_domain-modeling-made-functional-scott-wlaschin.md) [04:42]. Null is a value that claims to be a string and fails on use, so the type gave a false promise [Domain Modeling Made Functional - Scott Wlaschin](../01_talks/d1169a82d4_domain-modeling-made-functional-scott-wlaschin.md) [30:24]. A rule that the type cannot build, such as a contact with no way of being reached, never needs a check [Domain Modeling Made Functional - Scott Wlaschin](../01_talks/d1169a82d4_domain-modeling-made-functional-scott-wlaschin.md) [46:38].

**Axiom 2. The abstract object and its representation are different things, and cost lives in the representation.**
This axiom rests on Axiom 1: a representation picks a set of values, and different sets can denote the same object. The derivative is a linear map. Numbers and matrices are only representations of it [The Simple Essence of Automatic Differentiation - Conal Elliott](../01_talks/962bfd0385_the-simple-essence-of-automatic-differentiation-conal-elliot.md) [41:05]. The speaker says choosing the representation is where performance lives [The Simple Essence of Automatic Differentiation - Conal Elliott](../01_talks/962bfd0385_the-simple-essence-of-automatic-differentiation-conal-elliot.md) [07:03]. For a domain of a million dimensions, a matrix needs a million by a million identity and quadratic work [The Simple Essence of Automatic Differentiation - Conal Elliott](../01_talks/962bfd0385_the-simple-essence-of-automatic-differentiation-conal-elliot.md) [64:12]. Matrix multiplication is associative, but the cost depends on the association, and right association gives forward mode while left association gives reverse mode [The Simple Essence of Automatic Differentiation - Conal Elliott](../01_talks/962bfd0385_the-simple-essence-of-automatic-differentiation-conal-elliot.md) [71:07]. Data also has a cost that code does not: the VM optimizes code abstraction well, but every object pays for identity [Brian Goetz - Stewardship: the Sobering Parts](../01_talks/78d2514fad_brian-goetz-stewardship-the-sobering-parts.md) [46:22].

**Axiom 3. A contract decides which errors are detectable, and a wider contract trades the ability to call an input a bug for a defined result.**
This rests on Axioms 1 and 2: a contract is a statement about which inputs of a representation are valid. Undefined behavior is a symptom of an undetected programming error, not the disease [CppCon 2016: Chandler Carruth “Garbage In, Garbage Out: Arguing about Undefined Behavior..."](../01_talks/e2d918fc17_cppcon-2016-chandler-carruth-garbage-in-garbage-out-arguing.md) [11:34]. A wide contract forces a defined answer for every input, and it removes the ability to say the input is a programming error [CppCon 2016: Chandler Carruth “Garbage In, Garbage Out: Arguing about Undefined Behavior..."](../01_talks/e2d918fc17_cppcon-2016-chandler-carruth-garbage-in-garbage-out-arguing.md) [20:46]. A narrow contract is justified when it is checkable, valuable, easily explained and compatible with existing code [CppCon 2016: Chandler Carruth “Garbage In, Garbage Out: Arguing about Undefined Behavior..."](../01_talks/e2d918fc17_cppcon-2016-chandler-carruth-garbage-in-garbage-out-arguing.md) [21:32]. The narrow signed contract lets the compiler promote an index to 64 bits, and the unsigned version doubled the instructions in the bzip2 loop [CppCon 2016: Chandler Carruth “Garbage In, Garbage Out: Arguing about Undefined Behavior..."](../01_talks/e2d918fc17_cppcon-2016-chandler-carruth-garbage-in-garbage-out-arguing.md) [43:57].

> **Synthesis Note:** Wlaschin and Carruth reach the same lever from opposite sides. Wlaschin narrows the set of values so the invalid case cannot be constructed. Carruth narrows the set of inputs a caller may pass so the invalid case can be flagged. Both remove a "defined but wrong" result. The cards do not state this link.

**Axiom 4. The algebraic properties of a combining operator decide which execution strategies stay open.**
This rests on Axiom 2: an operator is part of the representation of a computation. Associativity means the grouping does not matter and is the key to parallelism [Four Solutions to a Trivial Problem - Guy Steele Jr.](../01_talks/f2aeb9e9c5_four-solutions-to-a-trivial-problem-guy-steele-jr.md) [39:01]. An accumulator loop is a linear spine, and a pairwise tree has height proportional to the logarithm of n [Four Solutions to a Trivial Problem - Guy Steele Jr.](../01_talks/f2aeb9e9c5_four-solutions-to-a-trivial-problem-guy-steele-jr.md) [05:05]. The identity of the operator, minus infinity for MAX, lets the empty case exist [Four Solutions to a Trivial Problem - Guy Steele Jr.](../01_talks/f2aeb9e9c5_four-solutions-to-a-trivial-problem-guy-steele-jr.md) [25:07]. In a distributed setting, commutativity removes the ordering cases, retries remove the loss cases, and idempotence absorbs the duplicates that retries create, so all behaviors collapse to one ["I See What You Mean" by Peter Alvaro](../01_talks/3b33f5bdfa_i-see-what-you-mean-by-peter-alvaro.md) [14:46].
**Axiom 5. Every decision about representation hardens, so the right amount of early commitment depends on how costly later change is.**
This rests on Axioms 1 to 4: each choice above removes options. Reality hardens like concrete: before an action there are many paths, after it there are few [Brian Goetz - Stewardship: the Sobering Parts](../01_talks/78d2514fad_brian-goetz-stewardship-the-sobering-parts.md) [37:09]. Autoboxing defined equality by identity, and the authors now regret it [Brian Goetz - Stewardship: the Sobering Parts](../01_talks/78d2514fad_brian-goetz-stewardship-the-sobering-parts.md) [58:42]. Sussman states the same problem from the other side: early decisions spread across the system, and the goal is to make their consequences cheap to change [We Really Don't Know How to Compute! - Gerald Sussman (2011)](../01_talks/84a34b456f_we-really-don-t-know-how-to-compute-gerald-sussman-2011.md) [09:14]. His proposed representation, a cell that holds information about a value instead of the value, accumulates facts monotonically and removes synchronization problems [We Really Don't Know How to Compute! - Gerald Sussman (2011)](../01_talks/84a34b456f_we-really-don-t-know-how-to-compute-gerald-sussman-2011.md) [33:47]. Abstraction layers are the other direction of the same trade: one line of code can reach a data center, where assembly would need 1,000 people working for 1,000 years [Jim Keller: Moore’s Law is Not Dead](../01_talks/15fc271324_jim-keller-moores-law-is-not-dead.md) [29:33].

## Genuine Tensions, Regime Boundaries & Broken Binaries

**Tension 1: dual numbers, clean or flawed.**
Sussman presents numbers of the form x plus dx passed through every primitive as an automatic chain rule that runs at full speed [We Really Don't Know How to Compute! - Gerald Sussman (2011)](../01_talks/84a34b456f_we-really-don-t-know-how-to-compute-gerald-sussman-2011.md) [16:50]. Elliott says the same representation permits a function whose value out depends on the derivative in, which is meaningless, and calls this a fundamental flaw [The Simple Essence of Automatic Differentiation - Conal Elliott](../01_talks/962bfd0385_the-simple-essence-of-automatic-differentiation-conal-elliot.md) [82:41]. The disagreement is about what a representation should rule out. Sussman accepts the risk and pays in proofs, while Elliott closes it with a value paired with a linear map.

**Tension 2: flexibility against proof.**
Sussman says he can pay correctness, or belief in correctness, for tremendous flexibility, and that generic extension leaves the new behavior unproved [We Really Don't Know How to Compute! - Gerald Sussman (2011)](../01_talks/84a34b456f_we-really-don-t-know-how-to-compute-gerald-sussman-2011.md) [21:31]. Wlaschin wants the compiler to check domain rules, like compile-time unit tests [Domain Modeling Made Functional - Scott Wlaschin](../01_talks/d1169a82d4_domain-modeling-made-functional-scott-wlaschin.md) [28:50]. Wlaschin also prefers the closed set of cases, because business modeling often wants the restricted set, where inheritance gives an open set [Domain Modeling Made Functional - Scott Wlaschin](../01_talks/d1169a82d4_domain-modeling-made-functional-scott-wlaschin.md) [27:14].

**Tension 3: act or wait when the answer is unknown.**
Goetz says that if you do not know the right answer, at least do not do the wrong thing, and he treats compatibility as the asset [Brian Goetz - Stewardship: the Sobering Parts](../01_talks/78d2514fad_brian-goetz-stewardship-the-sobering-parts.md) [35:38]. Sussman says the problem is evolvability and that tight specifications build brittle towers [We Really Don't Know How to Compute! - Gerald Sussman (2011)](../01_talks/84a34b456f_we-really-don-t-know-how-to-compute-gerald-sussman-2011.md) [22:16]. Goetz leaves doors open on purpose, for example by disclaiming any meaning for the identity of a lambda conversion result [Brian Goetz - Stewardship: the Sobering Parts](../01_talks/78d2514fad_brian-goetz-stewardship-the-sobering-parts.md) [37:09].

**Tension 4: define everything or narrow the contract.**
Carruth argues that defining all behavior picks a winner among platforms [CppCon 2016: Chandler Carruth “Garbage In, Garbage Out: Arguing about Undefined Behavior..."](../01_talks/e2d918fc17_cppcon-2016-chandler-carruth-garbage-in-garbage-out-arguing.md) [16:11]. Wlaschin argues for the opposite action on a different object: make the data type so narrow that the invalid case does not exist. These do not conflict on direction, but they differ on who pays. Carruth's cost falls on platforms, while Wlaschin's cost falls on the designer, who must ask a precise business question [Domain Modeling Made Functional - Scott Wlaschin](../01_talks/d1169a82d4_domain-modeling-made-functional-scott-wlaschin.md) [48:10].

**Regime boundaries.**
- **Clear:** Not established by these sources. No card is classified as Clear.
- **Complicated:** The Elliott, Wlaschin, Steele, Carruth and Alvaro cards are classified Complicated. Here the representation can be analyzed in advance, so choose it by analysis. Steele's glob operator is claimed associative on informal justification and tests, not proof, so even here a check on the operator matters [Four Solutions to a Trivial Problem - Guy Steele Jr.](../01_talks/f2aeb9e9c5_four-solutions-to-a-trivial-problem-guy-steele-jr.md) [51:25].
- **Complex:** The Sussman, Goetz and Keller cards are classified Complex. Here the future use is not known, so leave doors open. Goetz warns that the obvious answer can be wrong and that a small change is never minor at scale [Brian Goetz - Stewardship: the Sobering Parts](../01_talks/78d2514fad_brian-goetz-stewardship-the-sobering-parts.md) [24:44]. Keller shows teams that believed a limit and did not prepare [Jim Keller: Moore’s Law is Not Dead](../01_talks/15fc271324_jim-keller-moores-law-is-not-dead.md) [04:44].
- **Chaotic:** Not established by these sources.

**Where each approach fails.**
- The accumulator is superb for one processor but gives no parallelism. The merge saves time but takes more space and may need heap allocation [Four Solutions to a Trivial Problem - Guy Steele Jr.](../01_talks/f2aeb9e9c5_four-solutions-to-a-trivial-problem-guy-steele-jr.md) [36:41].
- The function representation of a linear map is cheap to build and fails for a high-dimensional domain with a one-dimensional result [The Simple Essence of Automatic Differentiation - Conal Elliott](../01_talks/962bfd0385_the-simple-essence-of-automatic-differentiation-conal-elliot.md) [64:59].
- Confluence works for the monotonic fragment. A checker for the full language would decide halting ["I See What You Mean" by Peter Alvaro](../01_talks/3b33f5bdfa_i-see-what-you-mean-by-peter-alvaro.md) [44:03].
- The cost of many small types is Not established by these sources.

**Broken binaries.**
- **Abstraction against speed.** Goetz says developers shred an array of points into primitive arrays to regain locality, and the platform must stop forcing a choice between abstraction and performance [Brian Goetz - Stewardship: the Sobering Parts](../01_talks/78d2514fad_brian-goetz-stewardship-the-sobering-parts.md) [49:27]. Value types, which give up identity, are the proposed removal of the trade [Brian Goetz - Stewardship: the Sobering Parts](../01_talks/78d2514fad_brian-goetz-stewardship-the-sobering-parts.md) [50:13].
- **Modularity against efficient association.** Elliott says the two are at odds when the programmer picks the association, and he wants the compiler to pick it [The Simple Essence of Automatic Differentiation - Conal Elliott](../01_talks/962bfd0385_the-simple-essence-of-automatic-differentiation-conal-elliot.md) [70:20].
- **Sequential against parallel.** A solution built from prefix, suffix, zip and sum commits to neither strategy, and inlining gives either one [Four Solutions to a Trivial Problem - Guy Steele Jr.](../01_talks/f2aeb9e9c5_four-solutions-to-a-trivial-problem-guy-steele-jr.md) [34:22].

> **Synthesis Note:** Each broken binary has the same shape. The trade-off looked fixed because the decision was made at the wrong layer: in the program text, not in the compiler or VM. Moving the decision down a layer removes the trade. Keller's account of abstraction layers supports the direction but does not state this rule.

## Worked Example + Counterexample

> **Synthesis Note:** The system below is a constructed illustration. The facts about each technique come from the cards. The scenario itself is not in any talk.

**Setup.** Two replicas each hold a contact record for one user. The business states: a contact needs an email or a postal address. A verified email must come only from a verification service. The replicas must be merged after a network partition.

**Step 1: count the values.** Make email and postal address both optional and the type has four combinations, one of which has no contact way. Make both required and the rule is wrong. The fix is a choice of three cases, email only, postal only or both [Domain Modeling Made Functional - Scott Wlaschin](../01_talks/d1169a82d4_domain-modeling-made-functional-scott-wlaschin.md) [45:04] [Domain Modeling Made Functional - Scott Wlaschin](../01_talks/d1169a82d4_domain-modeling-made-functional-scott-wlaschin.md) [46:38]. The empty case is not constructible, so no later code checks for it.

**Step 2: remove the flag.** A boolean verified flag can be set by anyone. Replace it with a choice of unverified or verified email, where only the verification service can build the verified case [Domain Modeling Made Functional - Scott Wlaschin](../01_talks/d1169a82d4_domain-modeling-made-functional-scott-wlaschin.md) [42:02].

**Step 3: choose the merge.** Define a merge that takes two records and returns a record, and ask the three questions about it. Grouping must not matter, so the merge must be associative [Four Solutions to a Trivial Problem - Guy Steele Jr.](../01_talks/f2aeb9e9c5_four-solutions-to-a-trivial-problem-guy-steele-jr.md) [39:01]. Reordered messages must not matter, so it must be commutative. Duplicate deliveries from retries must not matter, so it must be idempotent ["I See What You Mean" by Peter Alvaro](../01_talks/3b33f5bdfa_i-see-what-you-mean-by-peter-alvaro.md) [14:46]. Give it an identity, the way minus infinity is the identity of MAX, so an empty replica merges cleanly [Four Solutions to a Trivial Problem - Guy Steele Jr.](../01_talks/f2aeb9e9c5_four-solutions-to-a-trivial-problem-guy-steele-jr.md) [25:07].

**Step 4: read the result.** With all three properties, the replicas give one outcome for any delivery order, and the merge may run as a balanced tree or a sequential loop [Four Solutions to a Trivial Problem - Guy Steele Jr.](../01_talks/f2aeb9e9c5_four-solutions-to-a-trivial-problem-guy-steele-jr.md) [34:22]. The type made the invalid states impossible, and the operator made the order irrelevant.

**Step 5: keep a way to ask why.** Record where each value came from, so a bad input can be traced and removed [We Really Don't Know How to Compute! - Gerald Sussman (2011)](../01_talks/84a34b456f_we-really-don-t-know-how-to-compute-gerald-sussman-2011.md) [47:47].

**Counterexample.** Add the rule: a verified email is revoked if no recheck has happened. The rule depends on the absence of a fact. Alvaro shows that a program that says commit if abort has not happened and abort if commit has not happened has two models, and each replica locks out the other conclusion once its rule fires ["I See What You Mean" by Peter Alvaro](../01_talks/3b33f5bdfa_i-see-what-you-mean-by-peter-alvaro.md) [26:15]. The same replicas now give different outcomes by order, and no choice of types removes this, because the type only lists the states and not the order of events. Wlaschin states that state machines are out of scope for the talk [Domain Modeling Made Functional - Scott Wlaschin](../01_talks/d1169a82d4_domain-modeling-made-functional-scott-wlaschin.md) [49:42]. Alvaro's remedy is a protocol that controls ordering only where ordering matters for the result ["I See What You Mean" by Peter Alvaro](../01_talks/3b33f5bdfa_i-see-what-you-mean-by-peter-alvaro.md) [48:41].

A second failure sits inside the example. Steele's merge is not constant time, because the glob combine has a log factor the speaker could not remove [Four Solutions to a Trivial Problem - Guy Steele Jr.](../01_talks/f2aeb9e9c5_four-solutions-to-a-trivial-problem-guy-steele-jr.md) [56:01]. Associativity alone does not make the merge cheap.

> **Synthesis Note:** The counterexample shows that the first three axioms describe what can be represented, while Axiom 4 covers only monotonic combination. A rule that needs "not yet" lives outside both. The cards support the two halves, and the join is my reasoning.

## Prediction & Applied Drills

**D1 (prediction).** A contact record has an optional email and an optional postal address. Before you count, predict how many presence combinations the record allows, and how many of them satisfy the rule "at least one way of being contacted". Then predict what happens to both numbers if the record becomes a choice of three cases. State which numbers change and which stay the same.

**D2 (prediction).** A function maps a domain of one million dimensions to one number, and you need its derivative as a data structure. Predict how many passes the function representation of the linear map needs to extract that data. Then predict which association of a long chain of linear maps is cheaper for this shape, and which mode that association gives.

**D3 (prediction).** Five messages go from a sender to a receiver that computes a function over them. Predict how many delivery cases exist when only loss is possible, and how many when only reordering is possible. Then predict which of the three properties, commutative, retrying or idempotent, you must add to collapse the cases when retries start producing duplicates.

**D4 (applied).** Pick an API you own that has a narrow contract, for example an index that must be in range or a function that must not receive a null. Apply the four tests Carruth gives for a narrow contract and score each one. Then name the tool or runtime check that would fire when a caller violates it, and say whether a wide contract would hide a bug or remove a cost.

**D5 (applied).** Find a loop in a real pipeline that starts from an empty value and updates it one input at a time. Write the combining operator as a merge of two partial results. List its identity and whether it is associative, commutative and idempotent. Say which strategy, sequential or parallel, the loop form forced and which one the merge form leaves open. Say what you would test to support the associativity claim.

**D6 (prediction).** A program holds an array of one million small immutable objects and reads every one in order. Predict what the memory layout looks like and where the cost comes from. Then predict what changes if the objects give up identity. Estimate the cost of one miss in arithmetic operations.

**D7 (applied).** Take a record or table definition in a system you know. List which fields are optional, what the constraints are, which fields must change together and which flag or plain integer carries a business rule. Redesign the type so that one impossible combination cannot be built. Then name one rule in the same system that your type cannot carry, and say what protocol or tool would have to carry it.
