### D1
**Key points:**
- Narrowed functions can be ruled out in debugging because their types never mention the emptied field. In the card's example about 812 lines drop to about 270 to inspect.
- If all three functions (header, body, footer) still take the whole state, none can be ruled out. The split only organizes code.
- If the header takes only a user and a count, the header is ruled out. The body may still need the whole state, so it stays in the search.
**Common traps:**
- Saying that splitting a long view into three functions reduces what you must inspect. It does not unless the inputs shrink.
- Saying the 714-line count proves a problem. The card calls it a sign that code may want organizing.
**Sources:** [Elm Europe 2017 - Richard Feldman - Scaling Elm Apps](../01_talks/63b9fd99c3_elm-europe-2017-richard-feldman-scaling-elm-apps.md) [09:15]; [Elm Europe 2017 - Richard Feldman - Scaling Elm Apps](../01_talks/63b9fd99c3_elm-europe-2017-richard-feldman-scaling-elm-apps.md) [14:38]; [Elm Europe 2017 - Richard Feldman - Scaling Elm Apps](../01_talks/63b9fd99c3_elm-europe-2017-richard-feldman-scaling-elm-apps.md) [10:02]; [Elm Europe 2017 - Richard Feldman - Scaling Elm Apps](../01_talks/63b9fd99c3_elm-europe-2017-richard-feldman-scaling-elm-apps.md) [02:23]

### D2
**Key points:**
- The four questions are which values are optional, what the constraints are, which fields are linked, and what the domain logic is. A plain record of strings and flags answers none of them.
- Answers that live in scattered code, not in the declaration, are the failure the talk names.
- A fix is a choice type that leaves the impossible case out, or a wrapper type with a private constructor for a value that carries a rule. The cost is more, shorter types.
- A flag that anyone can set is a risk. Making verified and unverified two cases removes the flag.
**Common traps:**
- Adding a validation function or a unit test and calling the rule part of the design. The talk wants the model to enforce the rule.
- Stating the rule once and treating it as final. The business may want a weaker rule.
**Sources:** [Domain Modeling Made Functional - Scott Wlaschin](../01_talks/d1169a82d4_domain-modeling-made-functional-scott-wlaschin.md) [04:42]; [Domain Modeling Made Functional - Scott Wlaschin](../01_talks/d1169a82d4_domain-modeling-made-functional-scott-wlaschin.md) [03:09]; [Domain Modeling Made Functional - Scott Wlaschin](../01_talks/d1169a82d4_domain-modeling-made-functional-scott-wlaschin.md) [42:02]; [Domain Modeling Made Functional - Scott Wlaschin](../01_talks/d1169a82d4_domain-modeling-made-functional-scott-wlaschin.md) [40:28]; [Domain Modeling Made Functional - Scott Wlaschin](../01_talks/d1169a82d4_domain-modeling-made-functional-scott-wlaschin.md) [45:51]

### D3
**Key points:**
- Some updates are lost to a race, because instances read the shared total, add and store, and some additions are overwritten.
- Making the update atomic restores the right answer but not simultaneous additions, so speed is gone.
- Adding pairwise gives a tree whose height is proportional to the logarithm of the count, not the count.
- Associativity, meaning grouping does not matter, is the property that allows the pairwise tree.
**Common traps:**
- Saying that marking a loop parallel always speeds it up.
- Saying atomic updates keep both correctness and parallel speed.
**Sources:** [Four Solutions to a Trivial Problem - Guy Steele Jr.](../01_talks/f2aeb9e9c5_four-solutions-to-a-trivial-problem-guy-steele-jr.md) [04:19]; [Four Solutions to a Trivial Problem - Guy Steele Jr.](../01_talks/f2aeb9e9c5_four-solutions-to-a-trivial-problem-guy-steele-jr.md) [05:05]; [Four Solutions to a Trivial Problem - Guy Steele Jr.](../01_talks/f2aeb9e9c5_four-solutions-to-a-trivial-problem-guy-steele-jr.md) [39:01]

### D4
**Key points:**
- A produced report that does not change is decoupled in time and language, so others can build on it. A setter or an API couples the caller to a running program and a language.
- Setup order is a hidden dependency. In the card's ActiveRecord example a stack of workarounds broke on upgrade because the order of setup steps changed.
- The caller's loss in a plain-data design is the convenience of the API. The card gives no measured size of this cost.
- A good layering is an information model first, then maybe an API, then maybe a DSL.
**Common traps:**
- Calling a DSL simple because it is short to write. Short to write is easy, not simple.
- Wrapping plain maps and lists in custom classes and calling that decoupling.
**Sources:** [Stuart Halloway - Narcissistic Design](../01_talks/4e69550e17_stuart-halloway-narcissistic-design.md) [06:20]; [Stuart Halloway - Narcissistic Design](../01_talks/4e69550e17_stuart-halloway-narcissistic-design.md) [31:03]; [Stuart Halloway - Narcissistic Design](../01_talks/4e69550e17_stuart-halloway-narcissistic-design.md) [07:52]; [Stuart Halloway - Narcissistic Design](../01_talks/4e69550e17_stuart-halloway-narcissistic-design.md) [12:31]

### D5
**Key points:**
- With one open flag per dropdown, two or more can be open, which the business rule forbids.
- With a single optional ID, zero or one dropdown is open, so the multi-open state cannot be represented.
- The fix is a change of data model, not extra checks in the update code.
**Common traps:**
- Adding a check in each dropdown handler that closes the others. That keeps the impossible state in the model and relies on every handler.
- Saying object-style local state is simpler because each piece owns its state.
**Sources:** [Elm Europe 2017 - Richard Feldman - Scaling Elm Apps](../01_talks/63b9fd99c3_elm-europe-2017-richard-feldman-scaling-elm-apps.md) [52:59]; [Elm Europe 2017 - Richard Feldman - Scaling Elm Apps](../01_talks/63b9fd99c3_elm-europe-2017-richard-feldman-scaling-elm-apps.md) [54:31]; [Elm Europe 2017 - Richard Feldman - Scaling Elm Apps](../01_talks/63b9fd99c3_elm-europe-2017-richard-feldman-scaling-elm-apps.md) [56:51]

### D6
**Key points:**
- An accumulator takes an input and a solution and returns a solution. A merge takes two solutions and returns a solution, and only the merge can be associative.
- To decide, state whether the operator is associative, commutative or idempotent, and give its identity. Addition is not idempotent and MAX is.
- Work that is inherently sequential, such as a single-user interaction, blocks the merge route. A representation such as a linked list can also force order.
- Accumulators save space and suit one processor, so keeping the loop can be the right answer.
**Common traps:**
- Assuming any loop can be turned into a merge. The associativity of the operator is a claim that needs evidence, and the speaker did not prove his own.
- Ignoring the extra space and the more complicated merge operator.
**Sources:** [Four Solutions to a Trivial Problem - Guy Steele Jr.](../01_talks/f2aeb9e9c5_four-solutions-to-a-trivial-problem-guy-steele-jr.md) [37:27]; [Four Solutions to a Trivial Problem - Guy Steele Jr.](../01_talks/f2aeb9e9c5_four-solutions-to-a-trivial-problem-guy-steele-jr.md) [39:01]; [Four Solutions to a Trivial Problem - Guy Steele Jr.](../01_talks/f2aeb9e9c5_four-solutions-to-a-trivial-problem-guy-steele-jr.md) [60:39]; [Four Solutions to a Trivial Problem - Guy Steele Jr.](../01_talks/f2aeb9e9c5_four-solutions-to-a-trivial-problem-guy-steele-jr.md) [08:07]; [Four Solutions to a Trivial Problem - Guy Steele Jr.](../01_talks/f2aeb9e9c5_four-solutions-to-a-trivial-problem-guy-steele-jr.md) [51:25]

### D7
**Key points:**
- If both fields are required, the rule is wrong, because the rule allows one of them to be missing.
- If both are optional, both can be missing, which also breaks the rule.
- A three-case choice (email only, postal address only, both) leaves the both-missing case out of the type.
- When the business restates the rule as "at least one way of being contacted" with a primary and an optional secondary, the new design allows two email addresses. The old rule does not survive as the same rule.
**Common traps:**
- Adding a unit test that both cannot be missing. The talk says the model should enforce the rule, not a test.
- Assuming the first statement of a business rule is the requirement.
**Sources:** [Domain Modeling Made Functional - Scott Wlaschin](../01_talks/d1169a82d4_domain-modeling-made-functional-scott-wlaschin.md) [45:04]; [Domain Modeling Made Functional - Scott Wlaschin](../01_talks/d1169a82d4_domain-modeling-made-functional-scott-wlaschin.md) [46:38]; [Domain Modeling Made Functional - Scott Wlaschin](../01_talks/d1169a82d4_domain-modeling-made-functional-scott-wlaschin.md) [48:10]; [Domain Modeling Made Functional - Scott Wlaschin](../01_talks/d1169a82d4_domain-modeling-made-functional-scott-wlaschin.md) [48:56]; [Domain Modeling Made Functional - Scott Wlaschin](../01_talks/d1169a82d4_domain-modeling-made-functional-scott-wlaschin.md) [45:51]
