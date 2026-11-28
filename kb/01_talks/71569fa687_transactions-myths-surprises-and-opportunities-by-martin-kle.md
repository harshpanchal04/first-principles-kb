# "Transactions: myths, surprises and opportunities" by Martin Kleppmann
**Speaker:** Martin Kleppmann | **Duration:** 41:08 | **URL:** https://www.youtube.com/watch?v=5ZjhNTM8XU8 | **Captions:** auto-en | **Visual Dependency:** low | **Schema:** A | **System Regime:** Multi-regime

> **Core Thesis:** The ACID letters and the isolation level names describe 1970s implementation details, not clear guarantees. Single-database serializability is achievable by three techniques, but across services it needs consensus, so open work remains on causality without coordination.

## Visual Map (Parts -> Connections -> Pattern)
```mermaid
flowchart TD
    A["System R lock tweaks in the 1970s"] -->|"spawned"| B["Many weak isolation levels"]
    B -->|"allow"| C["Read skew and write skew races"]
    C -->|"fixed inside one database by"| D["Two phase locking or serial execution or SSI"]
    D -->|"stop at"| E["Single database boundary"]
    E -->|"crossing it needs"| F["Atomic commit equals consensus"]
    F -->|"too brittle so teams build"| G["Sagas and apologies"]
    G -->|"lose"| H["Implicit causal ordering"]
    H -->|"open research"| I["Causality without coordination"]
```

| Conventional Assumption | First-Principles Reality | Concrete Story / Proof Anchor |
| :--- | :--- | :--- |
| ACID is a precise, shared contract, and the C is the C of the CAP theorem. | The letters are closer to a memory aid than a definition. The C is a property of how the application uses the database, not of the database. | Brewer's remark that ACID is "more pneumonic than precise", and the accounting invariant that credits must sum to debits [03:13] |
| If a database offers repeatable read or even something labelled serializable, race conditions are handled. | Isolation level names come from lock settings in one 1970s system. Only about half of the surveyed databases offer serializable, and it is the default in about three of 20. | The survey list of maximum and default isolation levels, plus Oracle calling its snapshot mode serializable [11:39] |
| Two transactions that write to different places cannot conflict, so a plain lock is enough. | Each transaction can read, decide, then write to a different place. The premise of the decision may be false by commit time. | Doctors Alice, Bob and Carol, where Alice and Bob both go off call and nobody is left [19:26] |
| Serializability needs heavy locking, so weak isolation is the only practical choice. | Serial execution and serializable snapshot isolation give serializability without long blocking locks, each with a price. | VoltDB executing transactions in serial order, and Postgres serializable snapshot isolation since version 9.1 [23:15] |
| Microservices that each own a database can still get transactions by adding a coordinator. | Cross-service serializability is an atomic broadcast problem, equivalent to consensus. It couples failure domains. | The unfriend then post events arriving in the wrong order at a notification service [35:45] |

## Core Mechanics & Invariants
- **Atomicity means abortability:** In ACID, atomicity is about faults, not concurrency. A transaction makes either all or none of its writes, so partial changes from an aborted transaction are rolled back and never seen. The speaker would rename it abort ability. [06:17]
- **Abort collapses failure classes:** A deadlock, a network problem, a violated integrity constraint, an application server crash, a database server crash or a pulled power cable all reduce to one thing to handle, an abort, and the usual response is a retry. [08:35]
- **Single-object operations are not transactions:** The point of a transaction is to wrap several mutations on several objects in one unit. The auction example is: mark the buyer on the listing, send an invoice, and do other writes, with a crash halfway leaving inconsistent state. [07:03]
- **Dirty reads and dirty writes:** Read committed forbids exactly two anomalies. A dirty read sees another transaction's uncommitted data. A dirty write happens when A and B both write X and Y, and X ends as B while Y ends as A, which no serial order can give. [13:12]
- **Read skew:** X and Y start at $500 each. A transfer moves $100, giving 400 and 600. A concurrent read-only transaction reads Y as 500 and later X as 400, so it sees $900 where $1,000 exists. A backup taken this way is inconsistent. Read committed allows this. [14:46]
- **Two ways to prevent read skew:** Take many locks, as SQL Server does under repeatable read and as System R did. Or use snapshot isolation by multiversion concurrency control, where the database keeps several versions of an item and gives each transaction the version at its time cut. Postgres and MySQL use the second. [17:06]
- **Write skew:** A transaction reads something, decides based on it, and writes the decision. Concurrent transactions write to different places, so they do not conflict at lock level. The on-call rule is that the count must stay at two or more before a doctor leaves. Both Alice and Bob see two, both leave, and the invariant breaks. In Oracle this cannot be prevented without explicit locks or materializing the conflict. [20:12]
- **Two-phase locking:** A read takes a shared lock. A shared lock allows other reads but blocks writes. The lock is held until the end of the transaction. A full-table analytics scan therefore locks the whole database against writes. [21:43]
- **Serial execution:** Run transactions one after another, which is serializable by construction. It needs the data in memory and the whole transaction shipped as a stored procedure. With about 100 microseconds per transaction the throughput is reasonable. VoltDB, which came from H-Store, works this way. [24:48]
- **Serializable snapshot isolation:** Start from snapshot isolation and add locks that do not block. They record in a ledger that a write conflicts with another transaction's read. At commit, an analysis decides whether committing could break serializability, and if so the transaction aborts and retries. This is optimistic, in contrast to pessimistic two-phase locking. Postgres uses it since 9.1. [26:20]
- **Why cross-service transactions are costly:** Serializable order means that for any two conflicting transactions someone decides which came first. That is atomic broadcast, which is equivalent to consensus, and linked to atomic commit and total ordering. [30:11]
- **Application-level substitutes:** A compensating transaction asks the first service to undo its action when a later step fails, which resembles abort and rollback in application code. An apology, such as a refund and a discount code when the warehouse ran out of stock, checks an integrity constraint after the fact. [32:32]
- **Consistent snapshot equals causality:** A snapshot is consistent if, whenever you see an item written after another item, you also see that other item. This can be implemented without global coordination or consensus. Proofs show it is the upper bound of consistency achievable without coordination. [38:04]

> **Extractor Note:** The captions render some names as "Joe helstein", "Peter bis", "H store", "day Tomic" and "Snapchat isolation". These are likely mis-transcriptions of other names, but the transcript does not confirm the spellings, so they are not relied on here.

## Failure Modes, Incentives & Boundary Conditions
- **Defaults hide the risk:** Read committed is the default on about half of the surveyed databases. A person who cannot explain the difference between read committed and repeatable read is making an isolation choice blind. [11:39]
- **Labels lie:** Some databases say repeatable read when they mean snapshot isolation. Oracle uses the name serializable for a mode that is not serializable. A system labelled serializable still needs a test of the actual behaviour. [17:06]
- **Locking pushes people to weak isolation:** The long shared locks of two-phase locking led people to refuse locking their whole database against writes. That pressure is why the weak levels exist. [22:30]
- **Serial execution has hard preconditions:** Each transaction waits for all earlier ones. A disk read, or an interactive client and server conversation over the network, makes it far too slow. It works only if transactions are very fast. [24:01]
- **Optimistic cost under contention:** Serializable snapshot isolation assumes a low conflict rate. High contention gives many aborts and restarts. Two-phase locking never lets non-serializable outcomes be seen, at the price of concurrency. [27:06]
- **Coordination amplifies failures:** With two-phase commit, one slow or silent service stops everyone else. That defeats the reason for splitting into services, which was independent failure domains. [31:45]
- **Wide-area consensus is weak:** Consensus over a wide area network with high and variable latency is handled badly by current protocols. This is why ZooKeeper is recommended to run in one data center. [31:45]
- **Lost causality in event flows:** The user unfriended someone and then posted a message. The notification service got the unfriend event after the post event because of a transient network glitch. It had already notified the ex-partner. The dependency was implicit in the user's timeline. [36:31]
- **Ad hoc transactions:** The speaker asserts that large microservice deployments contain an informal, slow, buggy version of half of transactions, and says outright that he has no evidence for this. [34:05]
- **Unsolved parts:** Tracking causality carries a large metadata overhead, and whether it can be made efficient is an open question. The talk describes mostly problems, because many solutions are still unknown. [38:50]

## See the Matrix (3 Questions to Ask in the Wild)
1. Which isolation level does each database in this system actually run, and has anyone tested it with a read-decide-write scenario like the on-call doctors rather than trusting the label?
2. Where does a business invariant, such as stock never below zero, get enforced, and is it checked inside one transaction, by explicit locks, or only repaired later by apologies?
3. When one user action touches two services through queues or RPC, what carries the order of those events, and what happens if the second event arrives first?

<details>
<summary><strong>Timestamped Evidence Ledger (Click to expand)</strong></summary>

| # | Time | Claim | Verbatim Transcript Snippet |
| :--- | :--- | :--- | :--- |
| 1 | [03:13] | Brewer called ACID a memory aid more than a precise term. | "Eric Brewer put this very politely when he said acid uh as a term is more pneumonic than precise" |
| 2 | [08:35] | Aborts reduce many failure types to one case. | "they allow you to collapse a whole range of different failure classes down into just one thing" |
| 3 | [11:39] | About half the surveyed databases lack serializable isolation. | "half of the database don't even support serializable isolation" |
| 4 | [20:12] | Write skew leaves the on-call invariant broken. | "we've got a database in which no doctors are on call and our our invariant has been violated" |
| 5 | [22:30] | A shared lock on a full scan blocks all writes. | "take a shared lock on the entire database which means that nobody can write to the database until that transaction has completed" |
| 6 | [24:01] | Serial execution makes each transaction wait for earlier ones. | "each transaction has to wait for all of the preceding ones" |
| 7 | [26:20] | Serializable snapshot isolation checks conflicts at commit time. | "at the end of a transaction when it's time to commit an analysis process happens and it looks at the various conflicts that occurred" |
| 8 | [30:57] | Atomic broadcast is equivalent to consensus. | "from a theoretical and also practical perspective it's actually equivalent to consensus" |
| 9 | [34:05] | The speaker's bold claim about microservice deployments. | "every sufficiently complex and large deployment of microservices contains an ad hoc informally specified bug ridden slow implementation of half of" |
| 10 | [38:04] | Causal consistency is the upper bound without coordination. | "nice proofs which show that this is actually actually the upper bound of consistency that can be achieved without coordination" |

</details>
