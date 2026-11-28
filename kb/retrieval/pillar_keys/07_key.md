### D1
**Key points:**
- The reload shows only what the edge cache nearest the person serves, so it says nothing about other edges or other regions.
- The Compiler Explorer change looked fine on reload and was found broken 8 hours and 14 minutes later.
- A visible immediate signal is not proof unless it covers every layer, so check from several places or add monitoring.
**Common traps:**
- Saying the change is safe because the effect was seen at once.
- Saying the reload proves the change reached users, with no mention of cache propagation.
**Sources:** `[CppCon 2019: Matt Godbolt “Compiler Explorer: Behind The Scenes”](../01_talks/24d403c263_cppcon-2019-matt-godbolt-compiler-explorer-behind-the-scenes.md) [48:44]`

### D2
**Key points:**
- The faulty iteration shows low greater than high, which reveals that the loop has no way out when the key is missing.
- Left in, the loop runs forever because the only exit is finding the key.
- The fix is to loop while low is less than or equal to high and to return a not found value.
- The live display shows the concrete values, so the creator does not have to simulate the code in the head.
**Common traps:**
- Saying the live display would find the bug without the creator choosing a key that is absent.
- Predicting an exception instead of an endless loop.
**Sources:** `[Bret Victor - Inventing on Principle](../01_talks/c5b0990088_bret-victor-inventing-on-principle.md) [21:53]`, `[Bret Victor - Inventing on Principle](../01_talks/c5b0990088_bret-victor-inventing-on-principle.md) [18:04]`, `[Bret Victor - Inventing on Principle](../01_talks/c5b0990088_bret-victor-inventing-on-principle.md) [17:18]`

### D3
**Key points:**
- A good answer states a measured loop time in minutes and names the hidden state between change and result, as in the two matrix questions on delay and on simulating the computer.
- A good redesign shows a concrete value beside the change or maps a process in time to space.
- Success is judged by a shorter measured loop, and by whether the creator can try more ideas, not by a feeling.
- The talks report feedback loops of one to two seconds, and of two seconds, as the reference points.
**Common traps:**
- Redesigning the dashboard without measuring the current delay first.
- Treating only the compile or run time as the delay and ignoring hidden state.
**Sources:** `[Bret Victor - Inventing on Principle](../01_talks/c5b0990088_bret-victor-inventing-on-principle.md) [13:26]`, `[Bret Victor - Inventing on Principle](../01_talks/c5b0990088_bret-victor-inventing-on-principle.md) [25:54]`, `[Alto System Project: Dan Ingalls demonstrates Smalltalk](../01_talks/779662ec38_alto-system-project-dan-ingalls-demonstrates-smalltalk.md) [116:12]`, `[CppCon 2019: Matt Godbolt “Compiler Explorer: Behind The Scenes”](../01_talks/24d403c263_cppcon-2019-matt-godbolt-compiler-explorer-behind-the-scenes.md) [03:19]`

### D4
**Key points:**
- Too few crashes: the tests say everything is good because no interesting behavior is reached, so a silent failure of the explorer.
- Too many crashes: no progress is made, so the invariant at the end tells the team little.
- The too-rare case looks like success, which is why the tuning needs a side channel that is hopefully not the customers.
- The effort goes into making bugs turn up more often and tuning the random number generators.
**Common traps:**
- Saying more crashes are always better.
- Saying a passing run proves the system is correct.
**Sources:** `[Autonomous Testing and the Future of Software Development - Will Wilson](../01_talks/dbc4c7e521_autonomous-testing-and-the-future-of-software-development-wi.md) [21:03]`, `[Autonomous Testing and the Future of Software Development - Will Wilson](../01_talks/dbc4c7e521_autonomous-testing-and-the-future-of-software-development-wi.md) [24:07]`

### D5
**Key points:**
- A wrong character in a live edit has caused trouble before, and a compiled change in the Smalltalk session had no revert.
- A recovery path must save state before the edit, for example a copy or checkpoint, and must be usable under pressure.
- The Smalltalk system preserved the faulty state faithfully, so a restore point must exist outside the running system.
- The cards do not say what a checkpoint would have cost on that hardware, so cost must be judged for the chosen system.
**Common traps:**
- Adding a warning to be careful as the recovery path.
- Assuming a live system can always undo its last change.
**Sources:** `[Alto System Project: Dan Ingalls demonstrates Smalltalk](../01_talks/779662ec38_alto-system-project-dan-ingalls-demonstrates-smalltalk.md) [124:49]`, `[Alto System Project: Dan Ingalls demonstrates Smalltalk](../01_talks/779662ec38_alto-system-project-dan-ingalls-demonstrates-smalltalk.md) [40:33]`, `[Alto System Project: Dan Ingalls demonstrates Smalltalk](../01_talks/779662ec38_alto-system-project-dan-ingalls-demonstrates-smalltalk.md) [125:34]`

### D6
**Key points:**
- Each term a reader must look up loses a share of readers, so the opening should map to a problem the reader has today.
- Users can use a pattern before they learn its general name, as with andThen and the StartApp example.
- Usability is the time from novice to a showable product, so the rewrite is judged by timing a novice.
- A good rewrite keeps the name for later and shows the action first.
**Common traps:**
- Replacing a technical term with a longer technical explanation.
- Judging success by how complete the README is rather than by how fast a newcomer acts.
**Sources:** `[Evan Czaplicki - Let's be mainstream! User focused design in Elm - Curry On](../01_talks/85425dbda8_evan-czaplicki-let-s-be-mainstream-user-focused-design-in-el.md) [21:48]`, `[Evan Czaplicki - Let's be mainstream! User focused design in Elm - Curry On](../01_talks/85425dbda8_evan-czaplicki-let-s-be-mainstream-user-focused-design-in-el.md) [26:29]`, `[Evan Czaplicki - Let's be mainstream! User focused design in Elm - Curry On](../01_talks/85425dbda8_evan-czaplicki-let-s-be-mainstream-user-focused-design-in-el.md) [08:41]`, `[Evan Czaplicki - Let's be mainstream! User focused design in Elm - Curry On](../01_talks/85425dbda8_evan-czaplicki-let-s-be-mainstream-user-focused-design-in-el.md) [28:02]`
