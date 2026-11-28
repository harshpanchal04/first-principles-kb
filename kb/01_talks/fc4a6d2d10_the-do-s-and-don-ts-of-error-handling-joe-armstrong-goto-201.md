# The Do's and Don'ts of Error Handling • Joe Armstrong • GOTO 2018
**Speaker:** Joe Armstrong | **Duration:** 45:31 | **URL:** https://www.youtube.com/watch?v=TTM_b7EJg5E | **Captions:** auto-en | **Visual Dependency:** low | **Schema:** A | **System Regime:** Complex

> **Core Thesis:** Failure cannot be eliminated, and one computer cannot survive its own failure, so build systems from isolated concurrent processes that detect an error, crash immediately, and let a supervisor elsewhere repair them, guarded by a tiny correct error kernel and by contracts that assign blame. [22:49]

## Visual Map (Parts -> Connections -> Pattern)
```mermaid
flowchart TD
    A["One computer can fail"] -->|"forces"| B["Several independent computers"]
    B -->|"implies"| C["Concurrency and message passing"]
    C -->|"enables"| D["Isolated processes joined by links"]
    D -->|"error detected"| E["Log to stable storage and crash"]
    E -->|"link message"| F["Supervisor higher in the tree"]
    F -->|"restarts or relaxes the task"| D
    C -->|"observed at the boundary"| G["Contract checker"]
    G -->|"names who is to blame"| F
```

| Conventional Assumption | First-Principles Reality | Concrete Story / Proof Anchor |
| :--- | :--- | :--- |
| Good type systems and proofs are enough to make software reliable. | A proof shows internal self-consistency, not that the program solves the real problem. Hardware can still be hit by lightning, and large assemblies of small proven things behave in ways nobody understands. | The panel debate with Tony Hall, where Armstrong said proof theorems do not help if the computer is hit by lightning. [02:35] |
| When a program meets an error it should try to repair itself in place. | The process that found the error may be the one that is broken. Trying to fix it makes matters worse, so crash and let another process repair it. | The heart attack analogy: a person who falls down cannot fetch their own defibrillator, someone in the front row must do it. [10:20] |
| Replicating hardware is a hardware problem and software errors are rare by comparison. | Hardware failure is uncommon and can be reduced by independent replication. Software fails far more often, so the design must assume software errors. | One unit failing at 10 to the minus 3 gives 10 to the minus 6 for two independent units and 10 to the minus 300 for a hundred. [01:49] |
| More numeric precision or matching results in two precisions shows the answer is right. | A program can deliver a wrong value without crashing. These silent and deadly errors are worse than noisy errors that crash. | The Rump formula, where 32 bit, 64 bit and 128 bit precision all gave wrong answers and the correct answer is negative. [34:33] |
| A client and a server with message formats described in JSON, XML or ASN.1 is a complete interface. | Formats say nothing about the order of messages. A protocol is a contract, and a contract checker between client and server can assign blame. | The file API where open, close, then read is illegal but the type system does not say so. [39:15] |

## Core Mechanics & Invariants
- **Fault tolerance defined:** a system is fault tolerant if it carries on working when things are wrong. It may not do everything it should, but it does not fall in a heap and stop. [00:16]
- **Replication arithmetic:** if one unit fails in a time interval with probability 10 to the minus 3 and units are independent, two failing together is 10 to the minus 6 and a hundred failing together is 10 to the minus 300. Reliability can be made as high as wanted provided replication and independence hold. [01:49]
- **Single computer is not enough:** with one computer that fails there is nothing to do, so several computers are needed. That implies concurrency, distribution and obeying the laws of physics for message delay. [03:23]
- **Silence is ambiguous:** after sending a message and getting no answer, the sender cannot tell a failed remote computer from a failed network without more evidence. About a remote node you only know how it was the last time it told you, as with the 200 dollars in a bank account. [04:55]
- **Message passing is the single model:** message passing is inevitable because separate machines can only talk by messages. Armstrong wants one way to program at planetary scale and at small scale, not shared memory locally and messages remotely. [07:14]
- **Asynchronous, not synchronous:** light does not travel infinitely fast, so two systems become inconsistent while a message is in flight. Erlang uses asynchronous message passing for this reason. [08:46]
- **Detect, then fix somewhere else:** building fault tolerant software boils down to detecting errors and doing something about them, but not locally, because the whole process may crash. [10:20]
- **Invariants and giving up:** for large assemblies the best approach is to write down invariants, check they are true, and if one is violated give up and start again. [13:26]
- **Six requirements:** the system must support concurrency, encapsulate errors, detect what the fault is, identify it, allow code to change while running, and keep stable storage so that after a crash the reason can be read. [21:16]
- **Degrade by trees:** computations are built into hierarchies. If a requirement cannot be met, drop it and do something simpler, then simpler again, so the system keeps working with reduced function. [22:03]
- **Error kernel:** the error kernel is the part that must be correct, all other code may be incorrect. In Erlang it is about 200 lines of code in ring zero, written years ago and hardly changed. [22:49]
- **Let it crash:** do not try to fix the error. Crash immediately and assume a supervisor higher in the tree will fix it. Reboot here means detecting that a process failed and restarting it, at sub microsecond speed, not seconds or minutes as in an operating system. [25:54]
- **Programmer rule when unsure:** log it to a log file in stable storage, then crash immediately. [26:40]
- **Links:** when a linked process dies, the other processes linked to it are sent a message saying it died. The link mechanism was invented by Mike Williams, as heard in the captions, not by Armstrong. [29:01]
- **Observational equivalence:** two black boxes are equivalent if the same inputs give the same observed outputs. What matters is the boundary, not the language inside. [38:27]
- **Three part architecture:** a client, a server and a contract checker in the middle that watches the protocol and says what went wrong and who went wrong. [40:00]

> **Extractor Note:** The captions render the term as "contract hacker" and the name as "Mike Williamson". These are likely mis-transcriptions of "contract checker" and "Mike Williams". The later sentence in the transcript uses "contract checker", which supports the first reading. The second reading is an inference.

## Failure Modes, Incentives & Boundary Conditions
- **Independence is required:** the 10 to the minus 300 figure holds only if the replicated hardware fails independently. If failures are correlated, the multiplication does not apply. [01:49]
- **Failure is permanent:** Armstrong holds that failure and inconsistency can never be eliminated, like cancer, so the system must work to a degree while parts fail. [03:23]
- **Wrong or missing evidence:** a missing reply fits two causes, a dead machine or a dead network, and the sender cannot separate them. A program that treats the last known remote state as current state breaks, for example the bank balance that changed a minute later. [04:55]
- **Repair in place makes it worse:** ignoring an error is bad, and trying to fix it gives a worse state. The rule is do not make matters worse. [25:54]
- **Sequential languages cannot crash a thread safely:** with one thread, a crash loses everything. Crash-and-restart only works when processes are isolated and linked. [26:40]
- **Silent errors:** an error the program does not know about, such as a wrong floating point result, never triggers a crash. Armstrong loves noisy errors and hates silent and deadly ones. [32:58]
- **More precision does not rescue:** getting the same answer in single and double precision does not mean it is right, and the order of brackets in a plus b plus c changes the rounding. [36:05]
- **Wrong error kernel:** if the error kernel is incorrect, all bets are off. It must log errors and restart failed things, and the most experienced programmers should write it, about 0.2 percent of the code in the system he names as heard. [42:19]
- **Incentive to engineer follows cost:** the amount of engineering depends on the cost of failure in lives or money, for example a 500 million dollar satellite launch against streaming music that stops for 30 seconds. [18:56]
- **Blame without instrumentation:** if 20 things are connected and one fails, an uninstrumented system cannot say which, so nobody can be blamed and the consumer just reboots. [20:30]
- **Contracts are unsolved:** formats such as JSON, XML and ASN.1 describe message shape, not sequence. Session types are the closest theory, and Armstrong says protobuf and RPCs are going in the right direction but are not adequate. Describing contracts will take 10 to 20 years. [43:52]

## See the Matrix (3 Questions to Ask in the Wild)
1. When a component in this system finds that it is in a bad state, does it try to repair itself, or does it log the fact and stop so that a different process can restart it?
2. Can you point to the smallest part of the system that must be correct, and is that part small, simple and written by your most experienced people?
3. When two connected services disagree about what happened, is there a checker on the wire that records the order of messages and says which side broke the agreement?

<details>
<summary><strong>Timestamped Evidence Ledger (Click to expand)</strong></summary>

| # | Time | Claim | Verbatim Transcript Snippet |
| :--- | :--- | :--- | :--- |
| 1 | [01:49] | Independent replication makes joint hardware failure extremely unlikely. | "the probability they'll both fail out at the same times ten to the minus six and if you get a hundred lots of hardware" |
| 2 | [04:09] | With no reply, the sender cannot know the cause. | "I send a message to a remote machine and I don't get an answer back I do not know why" |
| 3 | [04:55] | The two possible causes of silence are machine failure and network failure. | "remote computer can have failed or the communication network can have failed and I will never know why" |
| 4 | [10:20] | Errors must be fixed by someone other than the failing process. | "when you detect an error you want to fix it somewhere else" |
| 5 | [22:49] | The Erlang error kernel is tiny. | "the error kernel in our Lang is pretty small it's like 200 lines of code that's it it's in ring zero" |
| 6 | [25:54] | Do not repair, crash and let a supervisor handle it. | "don't try and fix stuff crash immediately and assume in the architecture" |
| 7 | [29:01] | A link delivers a death message to linked processes. | "the link means that if this process dies these other processes are going to get sent a message telling you that the process has died" |
| 8 | [32:58] | Silent wrong results are the worst kind of error. | "there are silent and deadly errors errors where the program does not crash but delivers an incorrect result" |
| 9 | [40:00] | The architecture adds a contract checker between client and server. | "the correct architecture for any system has three things in it it has a client and a server and the contract hacker in the middle" |
| 10 | [41:33] | The error kernel logs errors and restarts failed things. | "error kernel must be that part of the system that's responsible for logging errors and starting and restarting things that's the simplest thing" |

</details>
