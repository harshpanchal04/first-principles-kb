# Joe Armstrong & Alan Kay - Joe Armstrong interviews Alan Kay
**Speaker:** Joe Armstrong, Alan Kay | **Duration:** 1:16:55 | **URL:** https://www.youtube.com/watch?v=fhOHn9TClXY | **Captions:** auto-en | **Visual Dependency:** low | **Schema:** B | **System Regime:** Complex

> **Core Thesis:** Computing is a pop culture that ignores its past; systems that must scale to internet size need independent protected objects exchanging messages, meaning over data, and state advanced through labeled situations, thinking like biology and physics rather than like gears.

## Visual Map (Parts -> Connections -> Pattern)
```mermaid
flowchart TD
    A["Sketchpad and Simula ideas seen at Utah"] -->|"suggest"| B["Independent cells as objects"]
    B -->|"scaled to internet needs"| C["Messaging in place of procedure calls"]
    C -->|"needs"| D["Late bound meaning negotiated between objects"]
    D -->|"seen in"| E["Erlang and Linda in the 80s"]
    C -->|"but only did"| F["TCP IP without consistent objects"]
    F -->|"leaves"| G["Scaling problem unsolved"]
    G -->|"fed by"| H["Pop culture and first course habits"]
    H -->|"ignores"| A
```

| Conventional Assumption | First-Principles Reality | Concrete Story / Proof Anchor |
| :--- | :--- | :--- |
| An object is mostly a data structure with methods attached. | Kay says you cannot go lower than a whole computer, so the unit of design is a protected computer-like entity in process, and going to data structures or procedures is meaningless. | Simula objects as activities and processes, versus a Unix process costing about 2K bytes, which made simulating the number three with a process too expensive [10:59] |
| Programs scale by meshing procedure calls tightly, like gears. | At internet scale you have to move to messaging. Armstrong adds that CSP was too rigid, too gear-like and not enough biology-like. | Kay on 250 kinds of tissue cells sharing one DNA, one class object [11:44] |
| Changing state over time needs monads or other logical contortions. | McCarthy labeled every fact with the situation it was valid in, so going from situation three to situation four is purely functional, like tail recursion with a simultaneous assignment. | McCarthy's paper on situations, actions and causal laws, with the robot in Philadelphia on Monday and New York on Tuesday [18:43] |
| The internet is finished once TCP/IP works. | Kay says the team only did TCP/IP and not the consistent objects across the internet that the network needed, and then almost nothing more was done. | Licklider's 1963 memo about learning to communicate with aliens [52:44] |
| The big problem to solve is big data. | Kay says the problem is big meaning, because people turn sub-problems into the problem. | Kay's exercise of writing down 25 beliefs in computing and putting a not in front of each [60:23] |

## Core Mechanics & Invariants
The talk is a conceptual argument. The chain below follows it in order.

- **1. Premise, the lowest unit is a whole computer:** Kay saw Sketchpad, then Simula, then thought of biological cells, time-shared virtual machines and computers on a network. His conclusion was that you cannot go lower than a computer, so data structures and procedures are the wrong atom. [10:13]
- **2. Evidence, objects hide ugliness and run as processes:** In Simula the Algol block became an entity with state and a main routine, and the Algol stack had to go so that many blocks could exist at once. The not quite objects could hide ugly internals and look nice from the outside. [07:49]
- **3. Evidence, the engineering constraint:** The overhead of a time-shared process like Unix was about 2K bytes, so a process could not model something as small as the number three. This is the gap between the idea and the machines of that time. [10:59]
- **4. Evidence, scale forces messaging and generic messages:** Biology works at scales millions and billions of times larger than usual computing scales. Kay concluded that gear-like meshing of procedure calls has to give way to messaging, and from his algebra major he took the idea of generic messages that stress similarity over difference. [11:44]
- **5. Evidence, meaning is negotiated, not fixed:** Kay says you cannot know exactly what you will call something at the other end of the internet, so binding must be looser and meanings negotiated, as programmers negotiate. He ties this to pattern matching in Meta II, Irons and PLANNER. [26:24]
- **6. Evidence, state advances by labeled situations:** McCarthy added to every piece of data or fact the timestamp of the situation in which it was valid. A step from one situation to the next is a purely functional step with no need for monads, like the effect of tail recursion. Kay says databases use this idea for transactions but most programming does not. [19:30]
- **7. Evidence, independent protected processes, many of them, fault tolerant:** Armstrong built a model of communicating processes drawn as bubbles and arrows. Roger Scargill showed him that his algebra was already a Prolog program. Kay praised Erlang for the problem set it chose: protected independent objects, huge numbers of them, with fault tolerance. [38:00]
- **8. Evidence, a design must be dimensioned for scale first:** Kay asks how many atoms are in the earth, says it is 10 to the 50, and argues that if you dimension for that you can scale down to one or two people, while starting from one or two and scaling up fails. [55:02]
- **9. Conclusion:** The central distinction is meaning against data, and a system that grows like biology against a machine built by hand. The axioms the talk leans on are: no central control, change while running, a node count up to a hundred billion, and communication between active entities that is like communicating with aliens. [50:24]

## Failure Modes, Incentives & Boundary Conditions
- **Pop culture forgets the past:** Kay says computing is not interested in the past, and asks how many in the audience read Herb Simon's Sciences of the Artificial. Ideas that were already worked out are then missed or redone badly. [02:25]
- **Languages age before they run fast:** By the time software engineering of a language is in good shape, the language is obsolete in the expressiveness it needs. Butler Lampson's point was that an operating system takes at least 3 years, and by then Moore's law has changed the design rules. [31:03]
- **Proud of the thing instead of the act:** Kay says you can only be proud of the fact that you did it, never of the thing, and the trade-offs between a clean idea and inconvenient reality must be kept alive. [30:16]
- **Slogans are a low-pass filter and management ignores them:** Armstrong told Ericsson managers to run 10 projects guaranteed to fail. They agreed, and then did nothing. Kay says the same for the slogan that you should fail at least 90 percent of the time to aim high enough. The incentive is that everybody loves change except the change part. [47:17]
- **Armstrong's own proposal was ignored:** He proposed on the Erlang mailing list that every process should be addressable and introspective, expected enthusiasm, and nobody did it, because it is very strange. [48:50]
- **The internet stalled at TCP/IP:** Once TCP/IP succeeded there was a huge stop. Even Google uses only a few hundreds of thousands to millions of computers, compared with the 10 billion or so that Kay says the idea needs. First programming course habits, algorithms and data structures, do not scale at all, and computer people have no sense of scaling. [53:31]
- **Inverse vandalism and the cloud:** Armstrong worries that many things are built because they can be built, and that storing everything in the cloud may lose history. [62:40]
- **Where the model breaks:** Kay himself says reality is often inconvenient to a scientist and illuminating to an engineer, and that Smalltalk-72 was nowhere like what they wanted. The talk gives no measurement that proves its scaling claims. It is argued from history, stories and analogy. Not established by this source for any quantitative test of the biology analogy. [29:31]
- **Context is hard to see:** McLuhan said people drive faster and faster into the future while steering only by looking in the rearview mirror. Kay says an idea that is not incremental is an escape from the context you are in. [70:20]

> **Extractor Note:** Several names are garbled in the auto-captions and are kept as heard: "Ingve" and "COMET" at [22:35], "Val" at [24:53], "Mona" at [61:09] (context suggests the speaker means monads, an inference), "Kessler" at [71:52], "Gelernter" at [36:27], and "software pitches of vacuum tubes" at [51:56].

> **Extractor Note:** The dates are as the speaker says them, and they are not all consistent. Kay says "November '66" with a thesis "about 3 years old" at [05:31] and gives 1963 for Sketchpad at [54:16]. Nothing here was corrected from outside knowledge.

## See the Matrix (3 Questions to Ask in the Wild)
1. When you read the codebase, is the smallest unit of design a protected entity that owns its state and talks only by messages, or is it a data structure with procedures that reach into it?
2. When this system adds ten times more nodes or users, which assumption from the first small version breaks first, and was the design ever dimensioned for the largest plausible size?
3. When state advances in this system, can you name the consistent situation each fact belongs to, or do fixes rely on clock order and workarounds to keep things in step?

<details>
<summary><strong>Timestamped Evidence Ledger (Click to expand)</strong></summary>

| # | Time | Claim | Verbatim Transcript Snippet |
| :--- | :--- | :--- | :--- |
| 1 | [10:13] | The lowest useful unit is a whole computer, not a data structure. | "Yes, you can't go lower than a computer if you want to do arbitrary things. So going to data structures is meaningless." |
| 2 | [10:59] | Process cost made tiny objects impractical on Unix. | "the overhead for each process was about 2K bytes. And what that meant was you couldn't simulate the number three with a Unix process" |
| 3 | [11:44] | Scale pushes design from procedure calls to messaging. | "get away from gear-like meshing of procedure calls and stuff and you have to go to something like messaging" |
| 4 | [19:30] | McCarthy labeled each fact with the situation where it was valid. | "every piece of what we'd call data or fact, he added the uh the timestamp of the situation this fact was valid in" |
| 5 | [20:16] | Situations let state advance functionally without monads. | "you can go from situation three to situation four by purely functional means. You don't need monads." |
| 6 | [31:03] | Building an operating system outlasts the hardware assumptions. | "it takes minimum 3 years to do an operating system. And by the time you have it done and successfully going" |
| 7 | [31:49] | The best languages of an era are assembly for the next. | "the best languages of an era should be the assembly code for the next languages." |
| 8 | [50:24] | The internet had to be changed while running. | "We have to be able to change everything in it while it's running cuz we don't get to stop it." |
| 9 | [53:31] | The internet stopped at TCP/IP and lacked consistent objects. | "We only did TCP/IP. We didn't do what the thing needed, which was to make consistent objects across the internet." |
| 10 | [70:20] | McLuhan: people steer by the rearview mirror. | "people are driving faster and faster into the future, but steering only by looking in the rearview mirror." |

</details>
