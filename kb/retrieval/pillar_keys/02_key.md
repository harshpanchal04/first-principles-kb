### D1
**Key points:**
- With independent units the joint failure chance is the product of the individual chances, so 10 to the minus 3 across 3,333 independent machines gives 10 to the minus 9999.
- The deciding property is independence. Replicas that share a rack, a power feed or a switch fail together, so the multiplication does not apply and the real number is far larger.
- Armstrong says the arithmetic is easy and making the machines independent is the hard part. A site far away from the first one is how he buys independence.
**Common traps:**
- Quoting 10 to the minus 9999 without checking whether the failures are correlated.
- Saying more replicas always help, even when they share one failure cause.
**Sources:** `[Systems that run forever self-heal and scale](../01_talks/49f2e3018d_systems-that-run-forever-self-heal-and-scale-by-joe-armstron.md) [08:32]` `[The Do's and Don'ts of Error Handling](../01_talks/fc4a6d2d10_the-do-s-and-don-ts-of-error-handling-joe-armstrong-goto-201.md) [01:49]` `[Systems that run forever self-heal and scale](../01_talks/49f2e3018d_systems-that-run-forever-self-heal-and-scale-by-joe-armstron.md) [35:27]`

### D2
**Key points:**
- One blocking call in a non-blocking single thread breaks the whole system, so all 30 clients stall together, not only the one whose handler read the disk.
- An uncaught exception kills the process and every connection in it at once, so all 30 connections drop. This is a failure, not a stall, and the clients see a closed connection.
- Both cases come from one failure domain. Dahl's own example is that losing about 20 uploads in one process is the problem.
**Common traps:**
- Predicting only the client whose request triggered the read is slow.
- Treating the exception as harmless because the bug is in the user's code. Dahl says the bug is the user's but the loss of the connections is still the problem.
**Sources:** `[Ryan Dahl - History of Node.js](../01_talks/34e720c7f6_ryan-dahl-history-of-node-js.md) [22:38]` `[Ryan Dahl - History of Node.js](../01_talks/34e720c7f6_ryan-dahl-history-of-node-js.md) [36:30]`

### D3
**Key points:**
- The unit that notices a bad state does not try to repair itself. It writes the reason to stable storage and stops immediately.
- A separate unit, linked to the first, is told of the death and restarts it. Armstrong calls this a supervisor higher in the tree.
- The restarted unit must be able to read its input and stable state again, because data is sacred and computation can be run again. The reason for the crash must be readable after the crash.
- Units that share memory or state break the design, because a crash can then leave another unit corrupt. Isolation comes first.
**Common traps:**
- Adding more retry and repair code inside the same unit, which the process that found the error cannot be trusted to run.
- Restarting without a log, so nobody can read why it stopped.
- A supervisor that is large and complex. The error kernel must be small.
**Sources:** `[The Do's and Don'ts of Error Handling](../01_talks/fc4a6d2d10_the-do-s-and-don-ts-of-error-handling-joe-armstrong-goto-201.md) [10:20]` `[The Do's and Don'ts of Error Handling](../01_talks/fc4a6d2d10_the-do-s-and-don-ts-of-error-handling-joe-armstrong-goto-201.md) [26:40]` `[The Do's and Don'ts of Error Handling](../01_talks/fc4a6d2d10_the-do-s-and-don-ts-of-error-handling-joe-armstrong-goto-201.md) [29:01]` `[Systems that run forever self-heal and scale](../01_talks/49f2e3018d_systems-that-run-forever-self-heal-and-scale-by-joe-armstron.md) [14:41]`

### D4
**Key points:**
- The two causes are a failed remote machine and a failed network. The sender cannot tell them apart from silence alone.
- If the machine failed, the balance may be unchanged or lost depending on the state it kept. If only the network failed, the balance may have changed a minute later while the client still holds the old figure.
- You only know a remote node as it was the last time it told you. The client needs fresh evidence from the node, or it must treat its balance as possibly stale.
**Common traps:**
- Treating a timeout as proof that the remote machine is dead.
- Treating the last seen value as the current value.
**Sources:** `[The Do's and Don'ts of Error Handling](../01_talks/fc4a6d2d10_the-do-s-and-don-ts-of-error-handling-joe-armstrong-goto-201.md) [04:55]` `[The Do's and Don'ts of Error Handling](../01_talks/fc4a6d2d10_the-do-s-and-don-ts-of-error-handling-joe-armstrong-goto-201.md) [08:46]`

### D5
**Key points:**
- Many workers that talk to one central process make it the choke point, so doubling workers does not double throughput past that point.
- A one-minute outage of the coordinator stops every worker that depends on it, so it is a single point of failure.
- A redesign spreads the role, for example more input or output elements added where one is missing, as the Demon Horde grid does. The cost is more elements and more coordination to keep consistent, and the cards do not give a general price.
**Common traps:**
- Adding workers and expecting linear scaling while the coordinator stays single.
- Replacing the coordinator with a second copy and ignoring the question of which copy is current, which the next pillar treats.
**Sources:** `[Systems that run forever self-heal and scale](../01_talks/49f2e3018d_systems-that-run-forever-self-heal-and-scale-by-joe-armstron.md) [68:21]` `[Robust-first computing: Demon Horde Sort (full version)](../01_talks/df397a54d7_robust-first-computing-demon-horde-sort-full-version.md) [16:20]` `[Systems that run forever self-heal and scale](../01_talks/49f2e3018d_systems-that-run-forever-self-heal-and-scale-by-joe-armstron.md) [20:53]`

### D6
**Key points:**
- The error kernel is the part that must be correct. In Erlang it is about 200 lines in ring zero, and Armstrong says it is a very small share of the system, written by the most experienced programmers.
- The kernel logs errors and restarts failed things. Its invariants are those two duties.
- If the share is large, shrink it by moving everything that is not logging and restarting out of it, so the rest of the code may be wrong without bringing the system down.
- If the kernel is incorrect, all bets are off.
**Common traps:**
- Listing business rules as kernel invariants.
- Putting recovery logic for each fault type inside the kernel, which makes it large.
**Sources:** `[The Do's and Don'ts of Error Handling](../01_talks/fc4a6d2d10_the-do-s-and-don-ts-of-error-handling-joe-armstrong-goto-201.md) [22:49]` `[The Do's and Don'ts of Error Handling](../01_talks/fc4a6d2d10_the-do-s-and-don-ts-of-error-handling-joe-armstrong-goto-201.md) [41:33]` `[The Do's and Don'ts of Error Handling](../01_talks/fc4a6d2d10_the-do-s-and-don-ts-of-error-handling-joe-armstrong-goto-201.md) [13:26]`

### D7
**Key points:**
- After the smaller damage the grid erases illegal atoms, refills and recovers, and the sorting error rises first and then falls.
- After the two thirds blast the categorical error rises to about a third, the sorting error is terrible, the grid jams, recovery takes longer and the grid stays somewhat anemic.
- An exact checker would report errors in both cases, because the design gives a close answer and not an exact one. The error is larger and lasts longer in the second case.
- The design should not be used for a requirement that needs an exact answer. The speaker puts exactness second to being in the ballpark.
**Common traps:**
- Predicting the same recovery time for both damage sizes.
- Predicting perfect recovery because the system rebuilds itself.
- Saying the grid detects the damage and repairs it. It has no damage detector.
**Sources:** `[Robust-first computing: Demon Horde Sort (full version)](../01_talks/df397a54d7_robust-first-computing-demon-horde-sort-full-version.md) [22:28]` `[Robust-first computing: Demon Horde Sort (full version)](../01_talks/df397a54d7_robust-first-computing-demon-horde-sort-full-version.md) [23:15]` `[Robust-first computing: Demon Horde Sort (full version)](../01_talks/df397a54d7_robust-first-computing-demon-horde-sort-full-version.md) [02:22]`
