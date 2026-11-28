# 02 Isolation, concurrency and crash-and-repair architecture

## Pillar System Map

```mermaid
flowchart TD
    A["Faults are certain"] -->|"forces"| B["At least two independent machines"]
    B -->|"requires"| C["Isolated processes with no shared memory"]
    C -->|"talk only through"| D["Copied asynchronous messages"]
    C -->|"detected by"| E["Links that report a death"]
    E -->|"trigger"| F["Supervisor elsewhere repairs"]
    F -->|"restores"| C
    H["Crash fast with a tiny error kernel"] -->|"feeds"| E
    C -->|"cost sets the grain"| G["Cheap processes or connections"]
    G -->|"pushed to the limit gives"| I["Single thread event loop"]
    I -->|"exposes"| J["One blocking call or one exception hits all"]
    D -->|"observed by"| K["Contract checker names who broke it"]
    L["Continual rebuild with no damage detection"] -->|"replaces"| F
```

Read the map from top left: certain faults force isolated units, isolation needs cheap units and message passing, and repair arrives from outside through links, while the event loop and the continual-rebuild grid show the two ends of the cost and design range.

## Prerequisites & Learning Objectives

Finish this pillar first: [Why complex systems stay up: margins, drift and operator resilience](01_failure-margins-operator-resilience.md).
This pillar is followed by [State, time and agreement between replicas](03_state-time-and-consistency.md), which takes up the replication questions that this chapter only opens.

After this chapter you can:
- After this chapter you can state why one computer cannot be fault tolerant and why independence, not the failure arithmetic, is the hard part.
- After this chapter you can explain why the process that finds an error should crash and a different process should repair it.
- After this chapter you can compare a process per unit of work, a single non-blocking thread and a grid of local elements by the cost each pays and the failure each one exposes.
- After this chapter you can name the information a sender lacks after silence, and say which designs assume it has that information.
- After this chapter you can place each approach in a regime and say where the cards do not support a regime claim.

## Bedrock Axioms & Progressive Mental Architecture

**Axiom 1. A fault tolerant system needs at least two independent machines.**
One machine is one failure, so the system must be distributed ([Systems that run forever self-heal and scale](../01_talks/49f2e3018d_systems-that-run-forever-self-heal-and-scale-by-joe-armstron.md) [35:27]).
The arithmetic is cheap: units that fail with probability 10 to the minus 3 give 10 to the minus 300 for a hundred independent units ([The Do's and Don'ts of Error Handling](../01_talks/fc4a6d2d10_the-do-s-and-don-ts-of-error-handling-joe-armstrong-goto-201.md) [01:49]).
The multiplication holds only if failures are independent, and Armstrong says making machines independent is the difficult part ([Systems that run forever self-heal and scale](../01_talks/49f2e3018d_systems-that-run-forever-self-heal-and-scale-by-joe-armstron.md) [08:32]).
Everything below is a way to buy that independence.

**Axiom 2. Independence needs isolation: no shared memory and no dangling pointers.**
Failure detection must work across machine boundaries, so data is copied and messages are asynchronous ([Systems that run forever self-heal and scale](../01_talks/49f2e3018d_systems-that-run-forever-self-heal-and-scale-by-joe-armstron.md) [36:58]).
A thread can corrupt another thread's data, which is why a thread does not give the isolation of an operating system process ([Systems that run forever self-heal and scale](../01_talks/49f2e3018d_systems-that-run-forever-self-heal-and-scale-by-joe-armstron.md) [48:23]).
Kay reaches the same unit from design instead of failure: you cannot go lower than a whole computer, so the protected computer-like entity is the atom ([Joe Armstrong & Alan Kay](../01_talks/489611caf8_joe-armstrong-alan-kay-joe-armstrong-interviews-alan-kay.md) [10:13]).

**Axiom 3. Isolated units can only talk by messages, and a message cannot prove a remote state.**
Separate machines can only exchange messages, so Armstrong wants one model at small and planetary scale ([The Do's and Don'ts of Error Handling](../01_talks/fc4a6d2d10_the-do-s-and-don-ts-of-error-handling-joe-armstrong-goto-201.md) [07:14]).
Silence has two causes, a dead machine or a dead network, and the sender cannot tell which ([The Do's and Don'ts of Error Handling](../01_talks/fc4a6d2d10_the-do-s-and-don-ts-of-error-handling-joe-armstrong-goto-201.md) [04:55]).
Kay says scale forces messaging in place of gear-like meshing of procedure calls ([Joe Armstrong & Alan Kay](../01_talks/489611caf8_joe-armstrong-alan-kay-joe-armstrong-interviews-alan-kay.md) [11:44]).

**Axiom 4. The process that finds an error may be the broken one, so repair must be external.**
Armstrong's rule is to detect the error and fix it somewhere else ([The Do's and Don'ts of Error Handling](../01_talks/fc4a6d2d10_the-do-s-and-don-ts-of-error-handling-joe-armstrong-goto-201.md) [10:20]).
A process cannot fix itself, like a person with a heart attack who needs a medic ([Systems that run forever self-heal and scale](../01_talks/49f2e3018d_systems-that-run-forever-self-heal-and-scale-by-joe-armstron.md) [53:02]).
So the program logs to stable storage and crashes ([The Do's and Don'ts of Error Handling](../01_talks/fc4a6d2d10_the-do-s-and-don-ts-of-error-handling-joe-armstrong-goto-201.md) [26:40]), a link delivers the death message ([The Do's and Don'ts of Error Handling](../01_talks/fc4a6d2d10_the-do-s-and-don-ts-of-error-handling-joe-armstrong-goto-201.md) [29:01]), and a supervisor higher in the tree restarts the work ([The Do's and Don'ts of Error Handling](../01_talks/fc4a6d2d10_the-do-s-and-don-ts-of-error-handling-joe-armstrong-goto-201.md) [25:54]).
This rests on Axiom 2: crash and restart works only when processes are isolated and linked ([The Do's and Don'ts of Error Handling](../01_talks/fc4a6d2d10_the-do-s-and-don-ts-of-error-handling-joe-armstrong-goto-201.md) [26:40]).
The only part that must be correct is the error kernel, about 200 lines in Erlang ([The Do's and Don'ts of Error Handling](../01_talks/fc4a6d2d10_the-do-s-and-don-ts-of-error-handling-joe-armstrong-goto-201.md) [22:49]).

**Axiom 5. The price of one isolated unit sets how finely you can isolate.**
An Erlang process takes about 300 bytes ([Systems that run forever self-heal and scale](../01_talks/49f2e3018d_systems-that-run-forever-self-heal-and-scale-by-joe-armstron.md) [47:37]).
A Unix process of Kay's era took about 2K bytes, too much to model the number three ([Joe Armstrong & Alan Kay](../01_talks/489611caf8_joe-armstrong-alan-kay-joe-armstrong-interviews-alan-kay.md) [10:59]).
A node process takes at least 13 megabytes and a connection about one kilobyte ([Ryan Dahl - History of Node.js](../01_talks/34e720c7f6_ryan-dahl-history-of-node-js.md) [48:09]).
Concurrent is not parallel: ten cores run ten processes in parallel and can interleave a million concurrent ones ([Systems that run forever self-heal and scale](../01_talks/49f2e3018d_systems-that-run-forever-self-heal-and-scale-by-joe-armstron.md) [33:57]).

**Axiom 6. When detection is itself unreliable, rebuilding can replace repair.**
The Demon Horde Sort puts robustness above correctness: later steps that trust earlier ones break when a bug or attacker changes the data ([Robust-first computing: Demon Horde Sort (full version)](../01_talks/df397a54d7_robust-first-computing-demon-horde-sort-full-version.md) [01:36]).
Each element has only a local event window and no global origin ([Robust-first computing: Demon Horde Sort (full version)](../01_talks/df397a54d7_robust-first-computing-demon-horde-sort-full-version.md) [05:27]).
The system keeps recreating itself, so damaged atoms are erased and refilled without a detector ([Robust-first computing: Demon Horde Sort (full version)](../01_talks/df397a54d7_robust-first-computing-demon-horde-sort-full-version.md) [22:28]).

> **Synthesis Note:** Axioms 4 and 6 are two answers to one problem, a unit that cannot be trusted to judge itself. Armstrong moves the judgment to a supervisor, and the grid removes the judgment and keeps refilling. The cards do not compare the two directly.

## Genuine Tensions, Regime Boundaries & Broken Binaries

**Tension 1. Process per unit of work against one non-blocking thread.**
Dahl's design puts everybody in a single thread, and one blocking component breaks the whole system ([Ryan Dahl - History of Node.js](../01_talks/34e720c7f6_ryan-dahl-history-of-node-js.md) [22:38]).
The cost is a single failure domain: one unhandled exception takes down all connections, in his example about 20 hour-long uploads ([Ryan Dahl - History of Node.js](../01_talks/34e720c7f6_ryan-dahl-history-of-node-js.md) [36:30]).
A process per request is too heavy for a server that answers in under a millisecond ([Ryan Dahl - History of Node.js](../01_talks/34e720c7f6_ryan-dahl-history-of-node-js.md) [47:21]).
Dahl concedes that Erlang has cheaper ways to fence off parts of a server ([Ryan Dahl - History of Node.js](../01_talks/34e720c7f6_ryan-dahl-history-of-node-js.md) [43:27]).
Armstrong adds that threads break isolation ([Systems that run forever self-heal and scale](../01_talks/49f2e3018d_systems-that-run-forever-self-heal-and-scale-by-joe-armstron.md) [48:23]).
Dahl's card marks the talk Complicated, and Armstrong's cards mark his talks Complex.
Not established by these sources: whether that regime difference explains the design difference.

**Tension 2. Detect and repair against rebuild without detection.**
Armstrong hates silent and deadly errors, where a program delivers a wrong result without crashing ([The Do's and Don'ts of Error Handling](../01_talks/fc4a6d2d10_the-do-s-and-don-ts-of-error-handling-joe-armstrong-goto-201.md) [32:58]).
The Demon Horde system says a system that keeps recreating itself needs no damage detection ([Robust-first computing: Demon Horde Sort (full version)](../01_talks/df397a54d7_robust-first-computing-demon-horde-sort-full-version.md) [23:15]).
The price is a close answer, not an exact one, and after losing two thirds of the machine the sorting error is terrible and recovery is slow ([Robust-first computing: Demon Horde Sort (full version)](../01_talks/df397a54d7_robust-first-computing-demon-horde-sort-full-version.md) [23:15]).
Where the output must be exact, the grid's own speaker puts exactness second ([Robust-first computing: Demon Horde Sort (full version)](../01_talks/df397a54d7_robust-first-computing-demon-horde-sort-full-version.md) [02:22]).

**Tension 3. Reject bad messages against negotiate meaning.**
Armstrong says accepting a message that breaks the protocol makes matters worse, so crash at once ([Systems that run forever self-heal and scale](../01_talks/49f2e3018d_systems-that-run-forever-self-heal-and-scale-by-joe-armstron.md) [41:34]).
Kay says you cannot know what you will call something at the other end of the internet, so binding must be looser and meanings negotiated ([Joe Armstrong & Alan Kay](../01_talks/489611caf8_joe-armstrong-alan-kay-joe-armstrong-interviews-alan-kay.md) [26:24]).
Armstrong's answer for contracts is a checker on the wire that assigns blame, though he calls contract description unsolved ([The Do's and Don'ts of Error Handling](../01_talks/fc4a6d2d10_the-do-s-and-don-ts-of-error-handling-joe-armstrong-goto-201.md) [43:52]).

**Tension 4. Live change against safe change.**
Kay says the internet must change while running because nobody can stop it ([Joe Armstrong & Alan Kay](../01_talks/489611caf8_joe-armstrong-alan-kay-joe-armstrong-interviews-alan-kay.md) [50:24]).
Ingalls shows the benefit, a turnaround of seconds, and the cost: a wrong character typed into the live system, and after a compiled change there was no way to revert ([Alto System Project: Dan Ingalls demonstrates Smalltalk](../01_talks/779662ec38_alto-system-project-dan-ingalls-demonstrates-smalltalk.md) [40:33]).
Armstrong's Erlang runs two code versions at once, with a `foo:bar` call jumping to the new one ([Systems that run forever self-heal and scale](../01_talks/49f2e3018d_systems-that-run-forever-self-heal-and-scale-by-joe-armstron.md) [54:35]).

**Regime boundaries.**
- **Clear:** Not established by these sources. No card is marked Clear.
- **Complicated:** Dahl's single thread wins while all work is non-blocking, connections are cheap and an exception can be contained. It fails at the first blocking call or batch-style sequential work ([Ryan Dahl - History of Node.js](../01_talks/34e720c7f6_ryan-dahl-history-of-node-js.md) [40:22]).
- **Complex:** Isolated, linked, supervised processes win where parts fail all the time and the system cannot stop. They fail when failures are correlated, because the 10 to the minus 300 figure then no longer applies ([The Do's and Don'ts of Error Handling](../01_talks/fc4a6d2d10_the-do-s-and-don-ts-of-error-handling-joe-armstrong-goto-201.md) [01:49]).
- **Chaotic:** Not established by these sources.
- **Multi-regime:** The Smalltalk card is marked multi-regime, and Ingalls' live editing fits where a person can watch the edit and quit and resume ([Alto System Project: Dan Ingalls demonstrates Smalltalk](../01_talks/779662ec38_alto-system-project-dan-ingalls-demonstrates-smalltalk.md) [124:49]).

**False binaries.**
- **Efficiency against fault tolerance.** Armstrong says pure message passing is for fault tolerance, not for speed ([Systems that run forever self-heal and scale](../01_talks/49f2e3018d_systems-that-run-forever-self-heal-and-scale-by-joe-armstron.md) [36:58]).
  He also says many small processes give multi-core speedup, which one big process does not ([Systems that run forever self-heal and scale](../01_talks/49f2e3018d_systems-that-run-forever-self-heal-and-scale-by-joe-armstron.md) [57:39]).
  > **Synthesis Note:** The cards show that the copy costs buy scale as well as safety. They do not say the copy never costs speed, so the binary dissolves only when the process is cheap.
- **Correct against crash-prone.** The error kernel must be correct and all other code may be wrong ([The Do's and Don'ts of Error Handling](../01_talks/fc4a6d2d10_the-do-s-and-don-ts-of-error-handling-joe-armstrong-goto-201.md) [22:49]).
  > **Synthesis Note:** Correctness is not removed. It is concentrated in a small part, so the rest of the code can be cheap and disposable.
- **Isolation against a shared bottleneck.** Many workers that talk to one central process make that process the choke point ([Systems that run forever self-heal and scale](../01_talks/49f2e3018d_systems-that-run-forever-self-heal-and-scale-by-joe-armstron.md) [68:21]).
  The grid spreads input atoms to avoid a lone input that would clog ([Robust-first computing: Demon Horde Sort (full version)](../01_talks/df397a54d7_robust-first-computing-demon-horde-sort-full-version.md) [16:20]).

## Worked Example + Counterexample

**Worked example. Dahl's movie upload server, redesigned step by step.**

Start with the facts from the card.
A node process holds tens of uploads, often an hour long each, and one unhandled exception kills about 20 of them ([Ryan Dahl - History of Node.js](../01_talks/34e720c7f6_ryan-dahl-history-of-node-js.md) [36:30]).

1. **Name the failure domain (Axiom 1 and 2).** The process is the unit of failure, and it holds many unrelated uploads. A module is a unit of service and a unit of failure, and failure should not propagate beyond it ([Systems that run forever self-heal and scale](../01_talks/49f2e3018d_systems-that-run-forever-self-heal-and-scale-by-joe-armstron.md) [40:48]). Here the module is too big.
2. **Price the smaller boundary (Axiom 5).** A process per upload costs at least 13 megabytes and about 40 milliseconds, against one kilobyte for a connection ([Ryan Dahl - History of Node.js](../01_talks/34e720c7f6_ryan-dahl-history-of-node-js.md) [49:42]). With 20 uploads this is affordable in memory terms, and the card states the cost is too heavy only for sub-millisecond answers ([Ryan Dahl - History of Node.js](../01_talks/34e720c7f6_ryan-dahl-history-of-node-js.md) [47:21]).
3. **Choose the cheapest boundary.** Dahl's own answer is the domain, a group of the connection, its timers and its database calls that can be torn down together ([Ryan Dahl - History of Node.js](../01_talks/34e720c7f6_ryan-dahl-history-of-node-js.md) [38:01]). An Erlang process at about 300 bytes gives the same boundary at a much lower price ([Systems that run forever self-heal and scale](../01_talks/49f2e3018d_systems-that-run-forever-self-heal-and-scale-by-joe-armstron.md) [47:37]).
4. **Add repair outside (Axiom 4).** The upload unit logs and crashes on an unknown state. A link tells a supervisor, which restarts that one upload ([The Do's and Don'ts of Error Handling](../01_talks/fc4a6d2d10_the-do-s-and-don-ts-of-error-handling-joe-armstrong-goto-201.md) [25:54]).
5. **Keep the supervisor tiny (Axiom 4).** It logs failures and restarts failed things, and that is the part to make correct ([The Do's and Don'ts of Error Handling](../01_talks/fc4a6d2d10_the-do-s-and-don-ts-of-error-handling-joe-armstrong-goto-201.md) [22:49]).

> **Synthesis Note:** The mapping of upload sessions to Erlang-style processes is my own. The cards describe both systems, but no card applies the Erlang design to this upload server.

Result: one bad upload costs one upload, not about 20.

**Counterexample. The same reasoning applied to replicated data.**

Try the same move on data held by two replicas.
Master A and replica B hold X. X is set to 10 and then to 20, and then A crashes. B answers 10, which is an unsafe value ([Systems that run forever self-heal and scale](../01_talks/49f2e3018d_systems-that-run-forever-self-heal-and-scale-by-joe-armstron.md) [22:25]).
Crash and supervisor restart did the job for the upload because the upload unit could be run again. Armstrong says computation is not sacred and data is: a computation can run anywhere if it can reach the data ([Systems that run forever self-heal and scale](../01_talks/49f2e3018d_systems-that-run-forever-self-heal-and-scale-by-joe-armstron.md) [14:41]).
Here the lost thing is the knowledge of what is current, and B cannot know that X is also on A ([Systems that run forever self-heal and scale](../01_talks/49f2e3018d_systems-that-run-forever-self-heal-and-scale-by-joe-armstron.md) [20:53]).
A remote node is known only as it was the last time it told you ([The Do's and Don'ts of Error Handling](../01_talks/fc4a6d2d10_the-do-s-and-don-ts-of-error-handling-joe-armstrong-goto-201.md) [04:55]).
A restart of A does not answer that question in the cards.
Not established by these sources: what A's restart recovers in this case.
Pushing the manager role onto a leader election fails too: votes get lost while voting, and a leader election library that was proved correct later elected two leaders ([Systems that run forever self-heal and scale](../01_talks/49f2e3018d_systems-that-run-forever-self-heal-and-scale-by-joe-armstron.md) [26:59]).

> **Synthesis Note:** Crash-and-repair protects computation that can be repeated. For state shared between replicas it needs an agreement mechanism on top. That is the subject of the next pillar and is not solved by supervision alone.

## Prediction & Applied Drills

**D1 (prediction).** A service has 3,333 replicas that each fail with probability 10 to the minus 3 in an interval. All replicas run on one rack, behind one power feed and one top-of-rack switch. Before you read any key, predict what number describes the chance that all replicas are down together, and name the property of the replicas that decides whether the textbook multiplication gives you that number.

**D2 (prediction).** A single-thread event loop server holds 30 long-lived client connections. A developer adds one synchronous disk read to a handler that all connections call. Predict what the 30 clients observe, then predict a second case: the same handler throws an exception that no code catches. Say how the two observations differ and why.

**D3 (applied).** Take a pipeline or service you can inspect, for example a job that calls three downstream services and retries inside its own code when one call looks wrong. Draw its units, mark which ones share memory or state, and mark where an error is handled. Redesign it so that the unit that notices a bad state logs and stops, and a separate unit restarts it. State what the restarted unit needs to be able to read so that restarting is safe.

**D4 (prediction).** A client sends a request to a remote machine and gets no reply. The client's code reads the last balance it saw from that machine and acts on it. Predict two different real causes of the missing reply, predict what each cause does to the balance the client holds, and say what evidence the client would need before acting.

**D5 (applied).** Pick a system you work with that has one central coordinator, queue or database that every worker calls. Estimate what happens to throughput as workers double, and what happens to the whole system when the coordinator is down for one minute. Redesign one piece so that the coordinator is no longer a single point of failure for input or output, and state the cost you pay for the change.

**D6 (applied).** Choose a component in a system you can inspect that has a very small part that must be correct and a very large part that may be wrong. Write down the invariants the small part must keep. Then count what share of the code it is, and say whether the people who wrote it are the most experienced on the team. If the share is large, propose how to shrink it.

**D7 (prediction).** A grid of local elements keeps itself about a third full, each element makes data a little better than it received it, and there is no central damage detector. A third of the grid is destroyed at once, then two thirds in a second run. Predict how the quality of output and the time to recover change between the two runs, and predict what an exact checker would report in each case. Then say which kind of requirement this design should never be used for.
