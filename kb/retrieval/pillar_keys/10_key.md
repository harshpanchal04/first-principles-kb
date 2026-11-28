### D1
**Key points:**
- Autoboxing enlarged the set of applicable overloads, so call sites that resolved uniquely became ambiguous and stopped compiling.
- Source compatibility (clients still compile) is hit first, and only for code that is recompiled. Code that is not recompiled keeps its old linkage, which is why separate compilation cuts across all the compatibility forms.
- The repair was to keep the old rule as step one: strictly applicable overloads first, loosely applicable second.
- The lesson is that a local view of one file hides the global effect, so no change at this scale is minor.
**Common traps:**
- Saying nothing breaks because the change only adds a convenience. The added conversion is what creates the ambiguity.
- Naming binary compatibility as the first failure. The card ties the autoboxing breakage to compilation of call sites.
**Sources:** `[Brian Goetz - Stewardship: the Sobering Parts](../01_talks/78d2514fad_brian-goetz-stewardship-the-sobering-parts.md) [23:56]` `[Brian Goetz - Stewardship: the Sobering Parts](../01_talks/78d2514fad_brian-goetz-stewardship-the-sobering-parts.md) [24:44]` `[Brian Goetz - Stewardship: the Sobering Parts](../01_talks/78d2514fad_brian-goetz-stewardship-the-sobering-parts.md) [20:51]`

### D2
**Key points:**
- The bugs the violation would have exposed stay hidden, and the code gives defined but possibly wrong results. Google found hundreds of arithmetic errors that would stay bugs forever with no way to find them.
- Passing tests are no evidence here, because without checking tools a contract violation stays latent until infrastructure changes.
- A definition that is good on one platform makes another platform slower with no benefit to its users, for example an unknown-count shift costing twice the hardware cost on WebAssembly.
- A defined result can still be wrong, and defining it removes the ability to call the input a bug.
**Common traps:**
- Saying the bugs are fixed because every input now has a result.
- Saying every platform pays the same cost. The cost lands on the platforms that differ from the chosen model.
**Sources:** `[CppCon 2016: Chandler Carruth “Garbage In, Garbage Out: Arguing about Undefined Behavior..."](../01_talks/e2d918fc17_cppcon-2016-chandler-carruth-garbage-in-garbage-out-arguing.md) [37:41]` `[CppCon 2016: Chandler Carruth “Garbage In, Garbage Out: Arguing about Undefined Behavior..."](../01_talks/e2d918fc17_cppcon-2016-chandler-carruth-garbage-in-garbage-out-arguing.md) [13:53]` `[CppCon 2016: Chandler Carruth “Garbage In, Garbage Out: Arguing about Undefined Behavior..."](../01_talks/e2d918fc17_cppcon-2016-chandler-carruth-garbage-in-garbage-out-arguing.md) [16:11]` `[CppCon 2016: Chandler Carruth “Garbage In, Garbage Out: Arguing about Undefined Behavior..."](../01_talks/e2d918fc17_cppcon-2016-chandler-carruth-garbage-in-garbage-out-arguing.md) [26:07]`

### D3
**Key points:**
- Choice one: rewrite from scratch. Cantrill's man page formatter case ended this way because rewriting was easier than working out what the author had done.
- Choice two: leave the routine alone as an opaque artifact. Either choice loses the original reasoning, and the cost lands on the next maintainer.
- The routine may be code that its authors did not understand either, so a missing explanation can mean a missing understanding.
- The remedy named in the talk is a comment that gives the narrative of why.
**Common traps:**
- Assuming the code explains itself.
- Assuming a rewrite is free. A rewrite discards what the old code encoded, and the card gives no data on rewrite cost.
**Sources:** `[Monktoberfest 2016: Bryan Cantrill - Oral Tradition in Software Engineering](../01_talks/e771c95e73_monktoberfest-2016-bryan-cantrill-oral-tradition-in-software.md) [34:50]` `[Monktoberfest 2016: Bryan Cantrill - Oral Tradition in Software Engineering](../01_talks/e771c95e73_monktoberfest-2016-bryan-cantrill-oral-tradition-in-software.md) [36:24]` `[Monktoberfest 2016: Bryan Cantrill - Oral Tradition in Software Engineering](../01_talks/e771c95e73_monktoberfest-2016-bryan-cantrill-oral-tradition-in-software.md) [43:21]`

### D4
**Key points:**
- Sort each change by form: binary (existing call sites still link), source (clients and subclasses still compile) and behavioral, plus subtle ones such as performance and serialization.
- Redesign so the old interpretation is tried first and the new one only gives meaning to cases that had none, as in strictly applicable before loosely applicable.
- Record the doors the redesign closes, because each decision narrows later options.
- If a change cannot keep the old interpretation, the card's answer is fewer, bigger changes, or doing nothing.
**Common traps:**
- Counting only the callers you can see. Separate compilation means only part of a system may have been recompiled.
- Listing only the new behavior and not the old behavior that must stay.
**Sources:** `[Brian Goetz - Stewardship: the Sobering Parts](../01_talks/78d2514fad_brian-goetz-stewardship-the-sobering-parts.md) [20:51]` `[Brian Goetz - Stewardship: the Sobering Parts](../01_talks/78d2514fad_brian-goetz-stewardship-the-sobering-parts.md) [25:30]` `[Brian Goetz - Stewardship: the Sobering Parts](../01_talks/78d2514fad_brian-goetz-stewardship-the-sobering-parts.md) [37:09]` `[Brian Goetz - Stewardship: the Sobering Parts](../01_talks/78d2514fad_brian-goetz-stewardship-the-sobering-parts.md) [14:37]`

### D5
**Key points:**
- Test the contract against checkable, significant value, easily explained and compatible with existing code.
- Name the tool or runtime check that fires on a violation. Without one, the violation stays latent and users disagree later as anger and not up front.
- If the rule fails a principle, the memcpy null rule is the card's example of a rule that passes none of them.
- The redesign adds a check, or changes the contract, so the violation becomes manifest.
**Common traps:**
- Justifying a narrow contract because a document says so.
- Skipping the existing-code principle. A narrow contract cannot make a widely used pattern a bug.
**Sources:** `[CppCon 2016: Chandler Carruth “Garbage In, Garbage Out: Arguing about Undefined Behavior..."](../01_talks/e2d918fc17_cppcon-2016-chandler-carruth-garbage-in-garbage-out-arguing.md) [21:32]` `[CppCon 2016: Chandler Carruth “Garbage In, Garbage Out: Arguing about Undefined Behavior..."](../01_talks/e2d918fc17_cppcon-2016-chandler-carruth-garbage-in-garbage-out-arguing.md) [22:18]` `[CppCon 2016: Chandler Carruth “Garbage In, Garbage Out: Arguing about Undefined Behavior..."](../01_talks/e2d918fc17_cppcon-2016-chandler-carruth-garbage-in-garbage-out-arguing.md) [23:04]` `[CppCon 2016: Chandler Carruth “Garbage In, Garbage Out: Arguing about Undefined Behavior..."](../01_talks/e2d918fc17_cppcon-2016-chandler-carruth-garbage-in-garbage-out-arguing.md) [23:50]` `[CppCon 2016: Chandler Carruth “Garbage In, Garbage Out: Arguing about Undefined Behavior..."](../01_talks/e2d918fc17_cppcon-2016-chandler-carruth-garbage-in-garbage-out-arguing.md) [54:50]`

### D6
**Key points:**
- The note must carry the why and the alternatives tried, as in the scar tissue comment. Comments live with the code and do not change its correctness.
- A module that only one person can explain is the risk Armstrong names: a system nobody understands in full should probably not be built, and each person pointing to someone else means trouble.
- An early decision that spreads all over the system makes later change touch a lot of code. The goal is to make its consequences cheap to change.
- The price of the extensible design is proofs or belief in correctness, so name which tests or proofs you give up.
**Common traps:**
- Writing a comment that restates what the code does.
- Proposing extensibility with no stated cost. The Sussman card says flexibility is paid for with correctness.
**Sources:** `[Monktoberfest 2016: Bryan Cantrill - Oral Tradition in Software Engineering](../01_talks/e771c95e73_monktoberfest-2016-bryan-cantrill-oral-tradition-in-software.md) [43:21]` `[Monktoberfest 2016: Bryan Cantrill - Oral Tradition in Software Engineering](../01_talks/e771c95e73_monktoberfest-2016-bryan-cantrill-oral-tradition-in-software.md) [42:34]` `[Joe Armstrong - Keynote: The Forgotten Ideas in Computer Science - Code BEAM SF 2018](../01_talks/13e23c7caf_joe-armstrong-keynote-the-forgotten-ideas-in-computer-scienc.md) [22:50]` `["We Really Don't Know How to Compute!" - Gerald Sussman (2011)](../01_talks/84a34b456f_we-really-don-t-know-how-to-compute-gerald-sussman-2011.md) [09:14]` `["We Really Don't Know How to Compute!" - Gerald Sussman (2011)](../01_talks/84a34b456f_we-really-don-t-know-how-to-compute-gerald-sussman-2011.md) [21:31]`
