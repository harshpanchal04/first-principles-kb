# "Testing Distributed Systems w/ Deterministic Simulation" by Will Wilson
**Speaker:** Will Wilson | **Duration:** 40:20 | **URL:** https://www.youtube.com/watch?v=4fFDFbi3toc | **Captions:** auto-en | **Visual Dependency:** low | **Schema:** A | **System Regime:** Complex

> **Core Thesis:** Distributed systems are hard to debug because their execution history is not a pure function of their inputs, so you fix that by simulating the whole system in one deterministic process where the simulator itself injects all the randomness and faults on purpose.

## Visual Map (Parts -> Connections -> Pattern)
```mermaid
flowchart TD
    A["Uncontrolled entropy from network and disk"] -->|"makes bugs unrepeatable"| B["Whole cluster in one deterministic process"]
    B -->|"needs"| C["Single thread pseudo concurrency via Flow"]
    B -->|"needs"| D["Simulated network and disk with seeded randomness"]
    C --> E["Test files with disruptions and invariant checks"]
    D --> E
    E -->|"finds bugs faster than customers"| F["Rerun same seed and debug with printf"]
    F -->|"bugs fixed and simulator hardened"| E
    E -->|"cannot cover"| G["Wrong OS contracts and code outside Flow"]
    G -->|"caught by real hardware cluster"| H["Power cycled backup cluster"]
    H -->|"findings feed back into"| D
```

| Conventional Assumption | First-Principles Reality | Concrete Story / Proof Anchor |
| :--- | :--- | :--- |
| Distributed bugs are hard because the systems are complicated. | Complexity is granted, but the real cause is missing repeatability: the history is not a pure function of the inputs. | A non-idempotent packet is lost in a "Time Warp", a retry happens, the old packet emerges and data is lost. A rerun works fine, so the fix cannot be verified [03:12] |
| You build the database first and test it afterwards. | Build a totally deterministic simulation of the database first, then add real disk and network talking on top. | For a couple of years there was no database at FoundationDB, only the simulation [04:46] |
| Randomness in tests is something to remove. | Randomness must be present, but only the kind the simulator puts there on purpose, driven by a seeded generator. | The seed of the pseudo random number generator becomes part of the program input [13:57] |
| Customers and production are the best bug finders. | The lab must find more bugs per CPU hour than customers do, by many orders of magnitude, so it raises fault rates and speeds up time. | Disks in simulation fail every two or three minutes, not every two or three years [21:38] |
| Hardware failures are independent random events. | Failures are correlated, so a Gaussian model hides cascades that simulation can produce on demand. | Hurst found that the 100-year flood and drought on the Nile were happening about once every 15 years [25:30] |

## Core Mechanics & Invariants
- **Three requirements:** the engineer needs single-threaded pseudo concurrency, a simulated implementation of every way a process talks to the outside world, and processes that are themselves deterministic. Real threads would bring the non-determinism back, so everything runs in one process [05:32]
- **Entropy on purpose:** all the randomness and entropy in the system must be randomness that the engineer put there on purpose [06:17]
- **Flow language layer:** the team wanted C++ for speed, rejected threads, found coroutines had their own issues, and was left with callbacks. Flow is a syntactic extension to C++ with actor model concurrency, physically single-threaded and entirely callbacks, produced by a compile step that targets C++ [07:03]
- **Actor example:** an asynchronous adder takes a future float and a float, waits for the future to become ready and returns the sum. The `actor` keyword is not C++. The declared return type is a future of float, while the body looks like it returns a plain float [08:35]
- **Generated code:** the compiler emits a new function and a new class. The function returns a future at once. Each wait statement ends a method of the class, sets a callback on the future that points to the next part of the actor, and yields to a centralized scheduler. At the end the class fulfills its promise and destroys itself [10:07]
- **Simulated network:** the program already had abstract interfaces for disk and network with Unix and Windows implementations, so a simulated implementation was dropped in beside them. A connection is a C++ class with internal state and buffers. A send waits to simulate latency on the sending side, waits again on the receiving side, copies bytes, then tells the receiver that bytes are available [12:26]
- **Fault roll on read:** every read from the simulated network rolls a random number. On bad luck, more rolls decide whether the peer closes the connection, this side closes it, or the connection fails and the read returns an error [13:12]
- **Determinism sources:** random numbers, for example in exponential back off, must come from a seeded generator. A clock check in an if statement or a check of free disk space makes the run non-deterministic [13:57]
- **Determinism check:** about 1% of runs are executed twice with identical inputs. At the end, the next value of each random number generator is compared. A mismatch means a determinism failure to track down [14:42]
- **Test file shape:** a test declares what the system should achieve and what will try to prevent it. The cycle test inserts a ring of keys and values, each pointing to the next, then runs 1000 transactions per second concurrently. Each transaction as a whole preserves the ring, though it may reorder it [16:16]
- **Ring as invariant:** an atomicity failure leaves a partial transaction and breaks the ring. A lack of isolation, where transactions clobber each other, breaks the ring or makes it shorter or longer. The check runs at the end and catches failures that are not crashes [17:03]
- **Disruptions in the example test:** random clogging of simulated connections, with a Swizzle flag that stops a subset on a rolling basis and brings them back in reverse order. Attrition kills 10 machines in total and leaves 3 on at any time. A configuration change inside the 30 seconds forces a coordination change that runs multi Paxos [18:35]
- **Harsher faults:** a machine whose later system calls each have a 1% chance of returning an error, graceful shutdown tests, killing a whole data center using the locality model, swapping the IP addresses of two machines, and copying data files between two computers [20:06]
- **Bug ification:** a macro, heard as "bugy", expands to code that runs only in simulation and only with small probability, keyed on a hash of the line number. Examples are sending packet B before packet A, sending less than what is ready, and never sending a timeout [23:58]
- **Hurst exponent:** independent trials give a Gaussian that falls off fast in the tails. A Hurst exponent above one half gives stable distributions with far more weight in the tails, so high sigma events happen much more often. The speaker says the exponent is the exact reciprocal of the alpha parameter [26:18]

> **Extractor Note:** The caption reads "Alpha of two corresponds to a herst exponent of2". The value is probably one half, because the same sentence says this is the Gaussian case. The name "Harris Hurst" at [24:45] is recorded as heard in the auto captions.

- **Scale:** the team estimates the equivalent of trillions of real world CPU hours, with 5 to 10 million simulation runs per night, each simulating a cluster for about five minutes to an hour or two [28:36]
- **Debugging method:** stepping through callback code in simulation is too hard for most people, so the team uses printf. The same inputs give the same events in the same order, so conditional printfs can be pushed deeper until the bug is cornered [30:09]

## Failure Modes, Incentives & Boundary Conditions
- **Packet lost then retried:** the first copy is delayed and emerges after the retry. A receiver that does not check how many times a non-idempotent packet was received applies it twice. The bug stays asymptomatic until the rare timing happens [01:37]
- **Packet reordering:** the sender always sends A then B, not by contract but by habit. The receiver treats that order as the contract. When A is delayed, B arrives first and the system breaks [03:12]
- **Determinism leaks:** programmers are trained to spot clock reads and disk space checks, and the speaker says they still get it wrong all the time. The 1% double run check is not exhaustive, and the speaker says it only guarantees finding such problems sooner rather than later [15:29]
- **Simulation can be wrong in two ways:** it is not brutal enough, so some real failure pattern never occurs in it, or the team misunderstands an operating system contract such as what fsync guarantees. The OS can also have a bug. The simulation is only as good as the team understanding of what the OS and hardware do [31:42]
- **Code outside Flow is untested:** software that was not written in Flow cannot be tested in simulation. Early FoundationDB used ZooKeeper for coordination state. The team found a power safety bug in it, reported it, and then replaced it with their own Paxos written in Flow [33:14]
- **Power loss and the installer:** after killing power on the backup cluster, one process did not come back. The data files had been durably synced, but the configuration files were missing or corrupt because apt had not called fsync. The process saw no configuration, thought it was new, saw data and panicked [34:01]
- **Real hardware is costly and slow:** the programmable network power supplies burn out after about two days and the team went through hundreds. SSDs do not like fast power toggling. The cluster never found a bug in the database itself, which the speaker takes as a sign that simulation works well, but it found bugs in other people's software [32:29]
- **Developer cycle time:** after a change the team runs about 10,000 simulations, which takes a minute or two, and hopes the 10 million night run catches subtler mistakes. The speaker says this breaks concentration and raises cycle time [35:32]
- **Open ideas, not solved:** staff who insert bugs to test the simulator, more hardware, two simulation frameworks on different principles, one for daily work and one for release, and more real world testing like the backup cluster [37:45]
- **Production versus simulation:** simulation runs production code, and only the real talking to disks and networks is not simulated. Simulation allows far more brutal tests than production. Real hardware can teach hardware facts the team did not know [39:17]

> **Extractor Note:** The caption has a gap between [35:32] and [37:00]. The sentence on how more hardware could raise productivity is cut off, so the speaker point about hardware there is only partly established.

## See the Matrix (3 Questions to Ask in the Wild)
1. If you run the same test twice with the same inputs, do you get the same event order, and do you ever compare an internal marker such as the next random number at the end to prove it?
2. Which assumptions does each consumer of an interface make about order, timing or delivery that the interface contract does not promise, and does any test randomize inside that contract to find out?
3. Which parts of the stack, such as installers, coordination services or the OS, sit outside your test harness, and what runs against real hardware with power cuts to cover them?

<details>
<summary><strong>Timestamped Evidence Ledger (Click to expand)</strong></summary>

| # | Time | Claim | Verbatim Transcript Snippet |
| :--- | :--- | :--- | :--- |
| 1 | [00:04] | Debugging distributed systems is almost as bad as a fork in the eye. | "debugging distributed systems is preferable to sticking a fork in your eye uh but not that preferable" |
| 2 | [03:12] | The root cause is that the history is not a pure function of the inputs, because the network is uncontrolled entropy. | "the execution history of this system is not a pure function of its inputs there's a source of entropy a source of Randomness which you do not control which is the network" |
| 3 | [04:46] | The company built only a simulation for a couple of years before the database. | "for actually a couple years there was no database there was just a simulation" |
| 4 | [14:42] | About 1% of runs are repeated to check determinism. | "some small percentage of our simulation runs I think right now about 1% we actually run them twice and then we check" |
| 5 | [16:16] | The cycle test needs each transaction to keep the ring intact. | "each transaction taken as a whole preserves the ring it may reorder stuff may move stuff around" |
| 6 | [18:35] | The attrition setting kills 10 machines in total and keeps 3 on at any time. | "we're going to kill 10 machines total over the course of the test and we're going to leave three on at any given time" |
| 7 | [21:38] | The lab must beat the real world on bugs found per CPU hour. | "you need to find more bugs per CPU hour than the real world uh by many orders of magnitude which is hard" |
| 8 | [22:26] | The team speeds up simulated time when the cluster is quiet. | "we can just speed up time and make many more Sim seconds pass per real world second than we did before" |
| 9 | [27:49] | The team estimates trillions of real CPU hours and 5 to 10 million runs per night. | "we estimate we've run the equivalent of trillions of real world CPU hours worth of tests we can run 5 to 10 million" |
| 10 | [34:01] | The missing configuration after power loss came from apt not calling fsync. | "the configuration files for the database were like non-existent or corrupt or something because apt had not called fsync" |

</details>
