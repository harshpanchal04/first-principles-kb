### D1
**Key points:**
- With two optional fields, presence gives 4 combinations (neither, email only, postal only, both). One of them has no contact way, so 3 satisfy the rule.
- The three-case choice (email only, postal only, both) has exactly 3 values, so the invalid combination is not constructible and needs no check. The valid count stays 3, and the invalid count drops from 1 to 0.
- A choice adds the sizes of its cases, and a pair multiplies the sizes of its parts, which is how the counts are found.
**Common traps:**
- Making both fields required, which breaks the rule when only one exists.
- Saying both optional is fine because a unit test will catch the empty case.
**Sources:** `[Domain Modeling Made Functional - Scott Wlaschin](../01_talks/d1169a82d4_domain-modeling-made-functional-scott-wlaschin.md) [23:23]` `[Domain Modeling Made Functional - Scott Wlaschin](../01_talks/d1169a82d4_domain-modeling-made-functional-scott-wlaschin.md) [45:04]` `[Domain Modeling Made Functional - Scott Wlaschin](../01_talks/d1169a82d4_domain-modeling-made-functional-scott-wlaschin.md) [46:38]`

### D2
**Key points:**
- The function representation needs n passes for an n-dimensional domain, one per one-hot basis vector, so about a million passes here.
- The matrix representation is also costly at this size: a million by a million identity and quadratic work.
- Left association is the cheaper choice for a one-dimensional result and gives reverse mode. Right association gives forward mode. The cost depends only on dimensions, which are known types at compile time.
**Common traps:**
- Saying forward mode is cheaper because it is simpler. The cost follows the dimensions, not the simplicity.
- Treating the matrix as the derivative itself, not as one representation of a linear map.
**Sources:** `[The Simple Essence of Automatic Differentiation - Conal Elliott](../01_talks/962bfd0385_the-simple-essence-of-automatic-differentiation-conal-elliot.md) [64:59]` `[The Simple Essence of Automatic Differentiation - Conal Elliott](../01_talks/962bfd0385_the-simple-essence-of-automatic-differentiation-conal-elliot.md) [64:12]` `[The Simple Essence of Automatic Differentiation - Conal Elliott](../01_talks/962bfd0385_the-simple-essence-of-automatic-differentiation-conal-elliot.md) [71:07]`

### D3
**Key points:**
- Loss alone gives 2 to the 5, which is 32 cases. Reordering alone gives 5 factorial, which is 120 cases.
- Commutativity removes the ordering cases, and sufficient retries remove the loss cases.
- Retries produce duplicate delivery, so idempotence is the property to add. With all three, the behaviors collapse to one outcome.
**Common traps:**
- Adding only retries and claiming the cases collapse, which leaves duplicates that change a non-idempotent result.
- Counting only the loss cases and ignoring that loss and reordering combine.
**Sources:** `[I See What You Mean by Peter Alvaro](../01_talks/3b33f5bdfa_i-see-what-you-mean-by-peter-alvaro.md) [14:00]` `[I See What You Mean by Peter Alvaro](../01_talks/3b33f5bdfa_i-see-what-you-mean-by-peter-alvaro.md) [14:46]`

### D4
**Key points:**
- The four tests are: checkable, significant value for some group of users, easily explained by a rational mental model, and compatible with existing code.
- A good answer names a check that actually fires. Without one, users disagree later as anger and not up front.
- A wide contract gives a defined result for every input, so it can hide a bug and removes the ability to call the input an error. Whether it also costs speed depends on the platform.
**Common traps:**
- Justifying the narrow contract because a standard or a spec says so. The memcpy null rule passes none of the four tests.
- Assuming a defined result is a correct result.
**Sources:** `[CppCon 2016: Chandler Carruth “Garbage In, Garbage Out: Arguing about Undefined Behavior..."](../01_talks/e2d918fc17_cppcon-2016-chandler-carruth-garbage-in-garbage-out-arguing.md) [21:32]` `[CppCon 2016: Chandler Carruth “Garbage In, Garbage Out: Arguing about Undefined Behavior..."](../01_talks/e2d918fc17_cppcon-2016-chandler-carruth-garbage-in-garbage-out-arguing.md) [20:46]` `[CppCon 2016: Chandler Carruth “Garbage In, Garbage Out: Arguing about Undefined Behavior..."](../01_talks/e2d918fc17_cppcon-2016-chandler-carruth-garbage-in-garbage-out-arguing.md) [54:50]`

### D5
**Key points:**
- An accumulator update takes an input and a solution, so its tree is a linear spine. A merge takes two solutions, so it can be associative and run as a balanced tree of logarithmic height.
- The answer should state the identity of the operator, as minus infinity is the identity of MAX, and say which of associative, commutative and idempotent hold. Addition is not idempotent but MAX is.
- The loop form forces the sequential strategy. The merge form leaves sequential or parallel open and costs more space.
- Associativity should be supported by tests, because Steele gave only informal justification and tests for his operator.
**Common traps:**
- Marking the loop parallel without making the update safe, which loses updates through races.
- Assuming associativity means constant-time combining. The glob combine was not constant time.
**Sources:** `[Four Solutions to a Trivial Problem - Guy Steele Jr.](../01_talks/f2aeb9e9c5_four-solutions-to-a-trivial-problem-guy-steele-jr.md) [04:19]` `[Four Solutions to a Trivial Problem - Guy Steele Jr.](../01_talks/f2aeb9e9c5_four-solutions-to-a-trivial-problem-guy-steele-jr.md) [36:41]` `[Four Solutions to a Trivial Problem - Guy Steele Jr.](../01_talks/f2aeb9e9c5_four-solutions-to-a-trivial-problem-guy-steele-jr.md) [39:01]` `[Four Solutions to a Trivial Problem - Guy Steele Jr.](../01_talks/f2aeb9e9c5_four-solutions-to-a-trivial-problem-guy-steele-jr.md) [51:25]`

### D6
**Key points:**
- An array of immutable objects holds references, each to a separate block with its own header, so reads chase pointers and miss the cache.
- Every object pays for identity, which exists to serve mutability and polymorphism, even when the object needs neither.
- A cache miss can cost 300 clock cycles, which at four instructions per cycle is up to about a thousand arithmetic operations.
- Without identity, values are immutable and final, take equality from state, and flatten into arrays and inline into other objects, so the layout becomes contiguous.
**Common traps:**
- Saying the VM optimizes the objects away. It optimizes code abstraction well, not data abstraction.
- Giving the cost of a miss as one or a few cycles.
**Sources:** `[Brian Goetz - Stewardship: the Sobering Parts](../01_talks/78d2514fad_brian-goetz-stewardship-the-sobering-parts.md) [47:54]` `[Brian Goetz - Stewardship: the Sobering Parts](../01_talks/78d2514fad_brian-goetz-stewardship-the-sobering-parts.md) [46:22]` `[Brian Goetz - Stewardship: the Sobering Parts](../01_talks/78d2514fad_brian-goetz-stewardship-the-sobering-parts.md) [50:13]`

### D7
**Key points:**
- The four questions to ask of a record are: which values are optional, what the constraints are, which fields are linked, and what the domain logic is.
- A strong redesign wraps a plain primitive in its own type, splits linked fields, replaces a flag with a choice, and moves validation to the edge where the data enters. The value is then never checked again.
- A rule that depends on the absence of a fact or on event order is not carried by the type. It needs a protocol that controls ordering only where ordering matters, as Alvaro describes. Wlaschin leaves state machines out of scope.
**Common traps:**
- Adding a unit test or a validation function and calling the rule enforced by design.
- Claiming types carry every business rule, including ones that depend on time or on a missing fact.
**Sources:** `[Domain Modeling Made Functional - Scott Wlaschin](../01_talks/d1169a82d4_domain-modeling-made-functional-scott-wlaschin.md) [04:42]` `[Domain Modeling Made Functional - Scott Wlaschin](../01_talks/d1169a82d4_domain-modeling-made-functional-scott-wlaschin.md) [36:37]` `[Domain Modeling Made Functional - Scott Wlaschin](../01_talks/d1169a82d4_domain-modeling-made-functional-scott-wlaschin.md) [49:42]` `[I See What You Mean by Peter Alvaro](../01_talks/3b33f5bdfa_i-see-what-you-mean-by-peter-alvaro.md) [48:41]`
