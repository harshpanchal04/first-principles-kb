### D1
**Key points:**
- The job reads Y as 500 before the transfer and X as 400 after it, so it sees 900 where 1,000 exists.
- This is read skew, not a dirty read or dirty write, because it reads only committed values. Read committed allows it.
- A backup taken this way is inconsistent. Snapshot isolation by multiversion concurrency control or many locks prevents it.
**Common traps:**
- Answering 1,000 because "committed data is consistent", or calling it a dirty read.
**Sources:** `["Transactions: myths, surprises and opportunities" by Martin Kleppmann](../01_talks/71569fa687_transactions-myths-surprises-and-opportunities-by-martin-kle.md) [14:46]`, `["Transactions: myths, surprises and opportunities" by Martin Kleppmann](../01_talks/71569fa687_transactions-myths-surprises-and-opportunities-by-martin-kle.md) [13:12]`, `["Transactions: myths, surprises and opportunities" by Martin Kleppmann](../01_talks/71569fa687_transactions-myths-surprises-and-opportunities-by-martin-kle.md) [17:06]`

### D2
**Key points:**
- Both replicas end with the same text, because operations name an anchor ID and not an index, and 3a still means the letter O after the first insert.
- No transformation by the network is needed.
- With index positions, the second operation would have to be rewritten, for example position 4 to 5, and it needs a transforming server. Forwarded unchanged it would give a wrong text such as "Hell!O".
**Common traps:**
- Saying the result depends on message order, or that a central server is required for any merge.
**Sources:** `[Conflict Resolution for Eventual Consistency • Martin Kleppmann • GOTO 2016](../01_talks/8dfcecdcdf_conflict-resolution-for-eventual-consistency-martin-kleppman.md) [32:29]`, `[Conflict Resolution for Eventual Consistency • Martin Kleppmann • GOTO 2016](../01_talks/8dfcecdcdf_conflict-resolution-for-eventual-consistency-martin-kleppman.md) [26:14]`, `[Conflict Resolution for Eventual Consistency • Martin Kleppmann • GOTO 2016](../01_talks/8dfcecdcdf_conflict-resolution-for-eventual-consistency-martin-kleppman.md) [26:59]`

### D3
**Key points:**
- Replica one that fires the commit rule first concludes commit. Replica two that fires the abort rule first concludes abort. Once one rule fires, the other conclusion is locked out.
- The cause is negation combined with self reference, which gives the program two models, so executions are nondeterministic.
- A protocol that controls ordering at that step restores one outcome.
**Common traps:**
- Blaming message loss or latency. The program has two meanings even on a perfect network.
**Sources:** `["I See What You Mean" by Peter Alvaro](../01_talks/3b33f5bdfa_i-see-what-you-mean-by-peter-alvaro.md) [26:15]`, `["I See What You Mean" by Peter Alvaro](../01_talks/3b33f5bdfa_i-see-what-you-mean-by-peter-alvaro.md) [27:01]`, `["I See What You Mean" by Peter Alvaro](../01_talks/3b33f5bdfa_i-see-what-you-mean-by-peter-alvaro.md) [48:41]`

### D4
**Key points:**
- A good answer states the rule as an invariant, as the card says the C belongs to how the application uses the database.
- A step that decides from absence or a count is non-monotone, and it needs ordering. Steps that only accumulate facts can use unique IDs, commutative merge and idempotent handling.
- If the rule spans two services, a full serial order means consensus and couples their failures, so check whether causal consistency is enough.
**Common traps:**
- Adding retries and calling the system consistent. Retries and idempotence fix loss and duplicates, not a stale premise.
**Sources:** `["Transactions: myths, surprises and opportunities" by Martin Kleppmann](../01_talks/71569fa687_transactions-myths-surprises-and-opportunities-by-martin-kle.md) [03:13]`, `["I See What You Mean" by Peter Alvaro](../01_talks/3b33f5bdfa_i-see-what-you-mean-by-peter-alvaro.md) [14:46]`, `["Transactions: myths, surprises and opportunities" by Martin Kleppmann](../01_talks/71569fa687_transactions-myths-surprises-and-opportunities-by-martin-kle.md) [38:04]`

### D5
**Key points:**
- With two replicas the master knows X is replicated on the other, but the other does not know it is replicated on the master. After X=10, X=20 and a crash of the master, the survivor answers 10 and cannot tell it is behind.
- Majority voting hides the minority that disagreed, so the vote cannot show who dissented.
- The honest answer is "I think it might be 10". Adding two-phase commit or leader election moves the problem, and election has its own failure modes. A concrete redesign that lets the survivor detect staleness is Not established by these sources.
**Common traps:**
- Claiming the replica can detect staleness from its own data, or that a proved algorithm removes the problem.
**Sources:** `["Systems that run forever self-heal and scale" by Joe Armstrong (2013)](../01_talks/49f2e3018d_systems-that-run-forever-self-heal-and-scale-by-joe-armstron.md) [22:25]`, `["Systems that run forever self-heal and scale" by Joe Armstrong (2013)](../01_talks/49f2e3018d_systems-that-run-forever-self-heal-and-scale-by-joe-armstron.md) [20:53]`, `["Systems that run forever self-heal and scale" by Joe Armstrong (2013)](../01_talks/49f2e3018d_systems-that-run-forever-self-heal-and-scale-by-joe-armstron.md) [26:59]`

### D6
**Key points:**
- Store each change as a fact with a time or situation label, and let reads derive the current value. This follows the McCarthy situation idea and Sussman's cells that accumulate information.
- Update in place makes sharing, distribution, concurrency and caching hard, so keeping history helps those.
- A named cost: deleted items must stay as tombstones, because IDs act as addresses, so storage grows. Metadata for causality also has an open efficiency question.
**Common traps:**
- Keeping history but still reading with last writer wins, which discards data.
**Sources:** `[Joe Armstrong & Alan Kay - Joe Armstrong interviews Alan Kay](../01_talks/489611caf8_joe-armstrong-alan-kay-joe-armstrong-interviews-alan-kay.md) [19:30]`, `["We Really Don't Know How to Compute!" - Gerald Sussman (2011)](../01_talks/84a34b456f_we-really-don-t-know-how-to-compute-gerald-sussman-2011.md) [33:47]`, `[Stuart Halloway - Narcissistic Design](../01_talks/4e69550e17_stuart-halloway-narcissistic-design.md) [25:42]`, `[Conflict Resolution for Eventual Consistency • Martin Kleppmann • GOTO 2016](../01_talks/8dfcecdcdf_conflict-resolution-for-eventual-consistency-martin-kleppman.md) [40:14]`

### D7
**Key points:**
- The first complaint is likely a lost edit: if delete wins, the soy milk style edit disappears. If the edit wins, the deletion is lost.
- Yes, the merged document can still break the schema, for example done true with no title, because per-field merging ignores the implicit schema.
- Every fix gives something up, and weights do not remove the arbitrary winner. Which complaint appears first is not established by these sources, so a justified guess is fine.
**Common traps:**
- Saying a delete-wins rule removes all conflicts, or that merging both edits needs a server.
**Sources:** `[Conflict Resolution for Eventual Consistency • Martin Kleppmann • GOTO 2016](../01_talks/8dfcecdcdf_conflict-resolution-for-eventual-consistency-martin-kleppman.md) [13:01]`, `[Conflict Resolution for Eventual Consistency • Martin Kleppmann • GOTO 2016](../01_talks/8dfcecdcdf_conflict-resolution-for-eventual-consistency-martin-kleppman.md) [44:56]`, `[Conflict Resolution for Eventual Consistency • Martin Kleppmann • GOTO 2016](../01_talks/8dfcecdcdf_conflict-resolution-for-eventual-consistency-martin-kleppman.md) [46:26]`, `[Conflict Resolution for Eventual Consistency • Martin Kleppmann • GOTO 2016](../01_talks/8dfcecdcdf_conflict-resolution-for-eventual-consistency-martin-kleppman.md) [50:21]`
