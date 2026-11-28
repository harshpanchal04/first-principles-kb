# "Systems that run forever self-heal and scale" by Joe Armstrong (2013)
**Speaker:** Joe Armstrong | **Duration:** 1:10:23 | **URL:** https://www.youtube.com/watch?v=cNICGEwmXLU | **Captions:** auto-en | **Visual Dependency:** low | **Schema:** A | **System Regime:** Complex

> **Core Thesis:** Fault tolerance needs isolated, concurrent processes on at least two machines that share nothing and detect failures, so other processes repair them remotely; scalability, testability and live upgrade then come free, and crashing beats defensive error handling.

## Visual Map (Parts -> Connections -> Pattern)
```mermaid
flowchart TD
    A["Faults are certain in big long lived systems"] -->|"forces"| B["Isolated processes with private memory"]
    B -->|"enables"| C["Links detect failure"]
    C -->|"notify"| D["Supervisor processes repair remotely"]
    D -->|"restore invariants for"| B
    A -->|"makes honest"| E["Let it crash"]
    E --> C
    B -->|"gives for free"| F["Scalability and testability"]
    F --> G["Speedup on multi core"]
    B -->|"gives for free"| H["Live code upgrade"]
```

| Conventional Assumption | First-Principles Reality | Concrete Story / Proof Anchor |
| :--- | :--- | :--- |
| Replication is easy: keep an odd number of copies, send in parallel, let the majority win. | The vote hides the case where the minority did not agree. With only two replicas, the survivor cannot say if its value is current. | Master A and replica B: X is set to 10, then to 20, then A crashes. B answers 10, which is an unsafe value. [22:25] |
| If a proof says the algorithm is correct, the code is correct. | A proof is only as good as its simplifying assumptions. | The Erlang leader election library was proved correct, ran for several years, then a bug report showed it electing two different leaders. [26:59] |
| Make a program fast first, then make it right. Use shared or lazy data to be efficient. | Fault tolerance forbids shared or lazy data across machines. You copy everything, because a crash would lose half of a split data structure. | The speaker says the reason for pure message passing is fault tolerance and not efficiency. [36:58] |
| A fault tolerant system can run on one machine. | One machine is one failure. You need at least two computers, so you must do distributed programming. | The general asked what happens if a nuke hits one exchange. A second site 400 km away makes the answer yes. [35:27] |
| Design for 10 users and scale up. | A design for a huge number scaled down is a different architecture. It is less efficient at 10,000 but you know it will scale. | Start at 9,999 nines and scale down. 3,333 independent machines at 10 to the minus 3 fail together with probability 10 to the minus 9999. [08:32] |

## Core Mechanics & Invariants
- **Independence is the whole difficulty:** If one machine fails with probability 10 to the minus 3, then 3,333 independent machines in parallel all fail together with probability 10 to the minus 9999. The arithmetic is easy. Making the machines independent is the hard part. [08:32]
- **Data is sacred, computation is not:** If a program crashes, run it again. A computation can run anywhere if it can reach the data. So the sub-problem is highly available data. [14:41]
- **Chord, step by step:** Take the MD5 hash of each machine IP address and sort the hashes. Take the MD5 hash of the key, here "mail number two". Find where the key hash falls in the sorted list. By convention, store the data on the machine with the first hash lower than the key hash, here machine S3. [17:01]
- **Replica by rehashing:** For a second replica, hash again. If the hash lands on the same machine, do it again. [17:47]
- **Majority voting is linear in time:** Wave one sends all messages in parallel and wave two collects replies. The master can proceed once more than half have answered, whether there are 5, 17 or 9,999 replicas. The speaker warns that forgetting the minority will "bite us in the bottom". [19:20]
- **The two replica asymmetry:** The master sends "set X is 10" to B and then to A. A knows X is replicated on B, but B does not know X is replicated on A. A client talks to a manager that runs the Chord algorithm and always talks to A first. [20:53]
- **Why the crash case is unsafe:** X is set to 10 and then to 20. A dies. The manager asks B and gets 10. The honest answer is "I think it might be 10". Programmers do not want that answer, so they add abstractions such as two-phase commit. [23:11]
- **Leader election is hard:** If the manager dies too, a new leader must be elected by vote while messages and voters are lost. The Paxos write-ups have 15 to 20 signal diagrams. [23:56]
- **Use industrial libraries:** Riak, and AMQP with RabbitMQ as a persistent message queue, already hold this work. Do not build replication yourself unless you are a research group that will spend 10 years. [28:33]
- **Six rules, with isolation as the biggest:** Processes must be isolated so that one cannot crash another. From isolation you get fault tolerance, scalability, reliability, testability, comprehensibility and the ability to upgrade code one component at a time. [31:38]
- **Concurrent is not parallel:** A 10 core CPU runs 10 processes in parallel and not 11. It can run a million concurrent processes by interleaving. [33:57]
- **Failure detection and no sharing:** Failure detection must work across machine boundaries. That implies no shared data and no dangling pointers, so data is copied and messages are asynchronous. [36:58]
- **Module as unit of failure:** Quoting Jim Gray, a module is both a unit of service and a unit of failure, and its failure should not propagate beyond the module. [40:48]
- **Fail fast:** A function should work correctly or detect the fault and stop. A long gap between a fault and its error makes backward analysis hard. [42:19]
- **Erlang primitives:** `spawn` creates a process, `pid ! message` sends to a mailbox, and `receive` pattern matches to take mail out. The VM is the postman, so sending is location transparent. [49:57]
- **Link invariant:** Link processes so that if one dies from an error, linked ones die too. The invariant is "if anyone dies, we all die". `spawn_link` creates a linked process, and a process that handles the exit signal gets it as a message instead of dying. [51:29]
- **Process cost:** About 300 bytes per process gives about 3 million processes per gigabyte, before the processes do anything. [47:37]
- **Two code versions at once:** A call written `foo:bar` jumps to the new version of module foo after an upgrade. A plain `bar` call stays in the old version. [54:35]

> **Extractor Note:** The speaker says "six rules" at [01:37], but the transcript does not list them as a numbered set. The topics from [29:19] to [39:15] are isolation, concurrency, at least two computers, failure detection, fault identification, live code upgrade, zero downtime and stable storage. Which six are meant is not established by this source.

> **Extractor Note:** The caption at [15:29] to [17:47] gives the sorted order and the "first lower value" convention only through speech. The hash values and the exact slide layout are not in the transcript.

## Failure Modes, Incentives & Boundary Conditions
- **Crash between the writes:** The unsafe value appears only in one ordering. A write reaches B with 10, then A takes 20, then A dies before B is updated. The system cannot tell whether B is current. [22:25]
- **Master death compounds it:** The manager that runs Chord can die as well as A. That moves the problem to distributed leader election, where votes can be lost while voting. [23:56]
- **Proof with hidden assumptions:** The proved leader election ran for years and then elected two leaders. The provers said they had made simplifying assumptions, and the library is only believed to be correct. [26:59]
- **Hidden voting structure:** Most databases hide the vote. If you want to know you got five commits and not three, you need a system such as Riak that lets you choose the level. [27:46]
- **Distributed systems are hard to test:** The systems are not homogeneous and cannot be put in the same state every time. They need special hardware. The team could book a test facility for two days in three weeks, which blocks continuous development. [13:54]
- **Postel's law breaks protocols:** Accepting a message that violates the protocol makes matters worse. The speaker says to crash immediately. [41:34]
- **Defensive handling in sequential code:** A sequential program has one process, so it must stay alive no matter what. When internal logic is violated, such as dividing by zero, it cannot logically continue. The speaker says all sequential languages get error handling wrong. [44:35]
- **Repair must be external:** A process cannot fix itself, like a person with a heart attack who needs a medic. Separate processes do the work, repair the work, and manage the workers. [53:02]
- **Threads break isolation:** A thread can corrupt another thread's internal data structures. That is the difference from an operating system process. [48:23]
- **One big process gets no gain:** Multi-core speedup depends on writing many small processes. A single big process gets none. The goal is about 75 percent of the CPU count, so eight times on 12 cores. [57:39]
- **Singleton bottleneck:** In the Concurix demo, many workers talk to one central process, and it becomes the choke point for scalability. [68:21]
- **Old code must keep running:** Long lived processes should finish on old code and take new code at the next start. Killing them because the code changed is not wanted. The speaker says today he would use multiple versions in one namespace with garbage collected code. [55:20]

## See the Matrix (3 Questions to Ask in the Wild)
1. If one machine in this system is smashed or unplugged right now, which other components stop or give wrong answers, and who else shares its memory or state?
2. When a component hits a state it cannot handle, does it stop at once and get repaired by a separate watcher, or does it carry on with defensive code and let the symptom show up much later?
3. Does the design need a stop-the-world upgrade or a midnight window, or can old and new code versions run side by side while one component at a time changes?

<details>
<summary><strong>Timestamped Evidence Ledger (Click to expand)</strong></summary>

| # | Time | Claim | Verbatim Transcript Snippet |
| :--- | :--- | :--- | :--- |
| 1 | [08:32] | Independent machines multiply failure probabilities, so 3,333 machines give 10 to the minus 9999. | "the probability that one thing fails is 10 to the minus three, if just get 3,333 independent machines and run them all in parallel" |
| 2 | [09:17] | Getting the reliability number is easy. Making machines independent is the difficult part. | "It's 9,999 reliability. That's pretty easy. Okay. So the difficult bit is making them independent." |
| 3 | [20:53] | With two replicas the knowledge is asymmetric. | "But B does not know that X is replicated on A." |
| 4 | [24:42] | A cited consensus paper calls Paxos very hard to understand. | "Paxos is exceptionally difficult to understand. The full explanation is notoriously opaque." |
| 5 | [26:59] | The proved leader election had a bug that elected two leaders. | "but then they got a bug report uh, that the leadership election was actually electing two different leaders, and it was reproducible." |
| 6 | [29:19] | Isolation is the most important property. | "all the things that are important the the the biggest bullet of all is isolation." |
| 7 | [42:19] | Fail fast means work correctly or detect the fault and stop. | "that either a function should function correctly or should detect the fault and stop operating" |
| 8 | [47:37] | Erlang processes are very small. | "They take about 300 bytes per process. You get three uh three processes per kilobyte." |
| 9 | [51:29] | Links enforce the rule that one death means all linked processes die. | "And if you want the invariant, if anyone dies, we all die." |
| 10 | [57:39] | The multi-core speedup goal is 75 percent of the CPU count. | "Our goal is to get like 75% of the number of CPUs in speed up." |

</details>
