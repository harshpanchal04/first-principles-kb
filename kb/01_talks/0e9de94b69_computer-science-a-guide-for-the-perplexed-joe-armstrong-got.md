# Computer Science - A Guide for the Perplexed • Joe Armstrong • GOTO 2018
**Speaker:** Joe Armstrong | **Duration:** 1:02:28 | **URL:** https://www.youtube.com/watch?v=rmueBVrLKcY | **Captions:** auto-en | **Visual Dependency:** low | **Schema:** A | **System Regime:** Multi-regime

> **Core Thesis:** Software has outgrown what any person can understand, so you must cut the field down to a few old, small, understandable things, because bad code and unexamined complexity grow while physics, people and money set the limits [07:19].

## Visual Map (Parts -> Connections -> Pattern)
```mermaid
flowchart TD
    A["Fifty years ago one person could learn everything"] -->|"software and languages multiply"| B["Gap between software we write and software we understand"]
    B -->|"reuse imports every old bug"| C["Bad code crowds out good code"]
    C -->|"complexity compounds"| B
    B -->|"answer is to cut lists hard"| D["A short personal list of papers books tools and languages"]
    D --> E["Few small pipeable understandable parts"]
    E -->|"reduces entropy"| B
    F["Physics sets limits on data and program in space time"] --> B
    G["Money and users decide what survives"] --> C
```

| Conventional Assumption | First-Principles Reality | Concrete Story / Proof Anchor |
| :--- | :--- | :--- |
| A good teacher gives a long reading list. | A long list is not read. A short list forces the author to take responsibility and decide what matters most. | The list of 15 books cut to 3, and the Ericsson 5G slide with 45 items where the speaker asked for the one most important thing [14:20] |
| To make a program faster, write a smarter algorithm or pick a faster language. | A better algorithm gives maybe six times. A language change gives more. The big gain is waiting for hardware. | Prolog to C gave maybe 50 times, while doing nothing for twenty years gives a million times [28:55] |
| Computer science studies the problems that people have. | The topics of research and the problems of the neighbours do not meet, and the industry solves the problem of making money. | Music from the Sonos system stops in the middle of a Chopin waltz, and rebooting the cable modem is the fix that works most often [07:19] |
| Version numbers such as HTTP 1.1 identify software well enough. | A version number is not precise enough to guarantee that a client and server work together. A checksum of the code is. | Early protocols were named by port number, then got a version in the header, and the next step is the sha-256 of the code [39:00] |
| Small UI improvements are worth the effort for users. | The cost to learn a change is so long that users reject it. | Four hours to route mail links to Gmail, 20 seconds saved so far, and a break-even after 24 years [57:06] |

## Core Mechanics & Invariants
- **The gap:** There is a gap between the software that we can write and the software that we can understand, and the speaker says it is largely due to mathematics [08:06].
- **A tiny program with no proof:** The 3n plus 1 problem. If n is odd, replace it by 3n plus 1. If n is even, divide by 2. The conjecture says every start value reaches 1. It appears true and nobody has proved it [08:06].
- **Undecidable or inconsistent:** The speaker, quoted in the captions as "girdle", says mathematics is either inconsistent or undecidable, and guesses that programming is both [08:52].
- **Cut the list:** Making lists is easy and removing items is hard. A reading list of 15 becomes 3. The total of the talk is 80 things, chosen from thousands, and the speaker calls it personal and biased [15:08].
- **One thing at a time:** Faced with a list of many items, ask which item is the most important. If nobody can answer, the speaker says get a new project manager [14:20].
- **Understanding is the limit on size:** The author the captions call "Nicolas Viet" says a system that no single individual understands in its entirety should possibly not be built, and that splitting a team into managers, designers, programmers and analysts is counterproductive [16:38].
- **Understanding test for a project:** If each person says that somebody else understands the other bit, the project will go pear-shaped [18:09].
- **Partitionable and non-partitionable tasks:** From Brooks and the IBM 360 project. Having a baby takes nine months and nine women do not make it one month. The industry acts as if programs partition across large teams, and the result is slower [22:47].
- **One build tool:** Learn make once and use it for every language, so a new language does not need a new build tool [18:55].
- **Text pipes:** In old Unix the output of one program is the input of the next, and text crosses the boundary, so programs in different languages connect. The speaker says GUIs and apps killed this, because apps sandbox data and have no programmable interface [34:19].
- **Shared blackboard:** Linda tuple spaces. Writers put problems on a shared blackboard. Many observers take one item, compute, and write the answer back. This gives parallelism [32:00].
- **Naming by content:** Replace a version number such as 1.2 with the sha-256 of the server software and of the client software known to work. The speaker goes further and says to name all things by checksum, put them in one directory, and drop names [39:00].
- **Speed arithmetic:** Moore's law gives a factor of about a thousand every ten years, so waiting twenty years gives a million times. The Cray-1 weighed eight tons and cost eight million dollars. The speaker gives a small machine of his own as about 200 Cray-1 units and the Nvidia Tesla P100 as about 10,000 [27:22].
- **Space and time law:** A computation can only take place when the data and the program are at the same point in space-time. A client that needs remote data must stop, ask, and carry on, and in the gap things can go wrong [50:41].
- **Stale answers:** A database that says Joe has a hundred dollars only says what it said last time. He may have spent half since. This is the double spending problem, solved fast with a central database and slowly with a blockchain [51:33].
- **Gresham's law for code:** Clipped gold coins drove good coins out of circulation. Bad software crowds out good software, because nobody earns money by maintaining software that has no errors [49:54].
- **Entropy control:** Early Unix had small disks, so programs were thrown away and the volume of stuff stayed small [52:22].

> **Extractor Note:** The captions write "Nicolas Viet" and "Vietze book" for the author the speaker calls the greatest programmer ever. The spelling is as heard and may be a mis-transcription. The speaker says this person made a language, an operating system and chips.

> **Extractor Note:** The captions say "the Pico machine" and "3540 op codes" for what the context shows is the P code machine and a count of about 35 to 40 op codes. The speaker's exact number is unclear in the captions.

> **Extractor Note:** The caption "the fourth kernel was like 24 kilobytes" is probably a mis-hearing of a language kernel. The size of 24 kilobytes is as heard and the term before it is not established.

## Failure Modes, Incentives & Boundary Conditions
- **Reuse imports bugs:** Every time you reuse something you inherit all its bugs and you are not aware of it. Fast machines hide horrible algorithms, and big memory lets you write any bad code. Distribution means you can break other people's programs as well as your own [24:19].
- **Perverse money incentive:** The industry does not solve the user's problem. It solves the problem of making loads of money, so it does not care about computer science or users [07:19].
- **Vendor lock-in and duplication:** The speaker says the same thing is implemented three times instead of once, which helps vendors and nobody else [19:40].
- **Nobody to blame:** When streaming stops, the user cannot tell if the fault is Sonos, the ISP, DNS or the modem. The speaker says that nobody on the planet knows why, and that the honest answer to neighbours is that nobody understands it [57:52].
- **Tests can be gamed:** The speaker chose a project on GitHub with many tests and documentation, and it was wrong, because programmers learn to pass their own test cases, and then you are in trouble if you write no more tests [53:58].
- **Trust is transitive and fragile:** Trust in a person such as Robert carries to the software he wrote. Software from a stranger on GitHub has bitten the speaker often, although it has also saved time [53:10].
- **Change in the UI does not pay back:** The speaker's cost-benefit analysis needed 24 years to break even, and the vendor may change the setting in a year [57:06].
- **Delayed feedback in the old Fortran loop:** A turnaround of three weeks and a compiler that stopped at the first syntax error forced the programmer to stare at the program before submitting it [04:11].
- **Management and personal limits:** The speaker says a bad boss will not change in two years, so leave. Hamming's biggest mistake was to talk to management very late. The speaker says he did not manage this himself [44:30].
- **Company health:** A falling balance sheet cuts speculative and exciting projects, while rising profit funds them, so the speaker advises checking the balance sheet before a job [47:35].
- **Lists and projects fail by overload:** A list of 45 items has no owner of priority, and a project with no single answer to the most important item cannot be done one thing at a time [14:20].
- **Boundary of the advice:** The advice is personal and biased by what the speaker learned and used, and the speaker says so [04:58].
- **Cost of a bigger system on the edge:** The speaker proposes to send programs to the data on personal devices so that people keep control of their data, and says not to write a program that cannot be controlled remotely [60:56].

## See the Matrix (3 Questions to Ask in the Wild)
1. In this codebase or project, can one named person explain every part of how it works, or does each person point to somebody else for the part they do not know?
2. When a list of priorities, dependencies or features is shown to you, can the owner name the single most important item, and what happens to the rest if the list is cut to three?
3. Do the tests in this system describe the required behaviour independently, or were they written and adjusted until the program passed them, and what is the evidence that a green run means it works?

<details>
<summary><strong>Timestamped Evidence Ledger (Click to expand)</strong></summary>

| # | Time | Claim | Verbatim Transcript Snippet |
| :--- | :--- | :--- | :--- |
| 1 | [08:06] | The 3n plus 1 rule is trivial to state but its properties are not proved. | "if n is odd replace it by 3n plus 1 and if n is even divided by 2" |
| 2 | [14:20] | When a list is too long, ask for the most important item and replace a manager who cannot answer. | "and ask them which the most important thing is and if they can't answer get a new project manager" |
| 3 | [22:47] | A non-partitionable job does not speed up when more people are added. | "baby is a non partition table job which takes nine months you can't you can't get nine women and do it in a month" |
| 4 | [28:55] | The largest speed gain comes from hardware growth, not from software work. | "a factor of a thousand every ten years the only program to go a million times faster you do nothing and wait for twenty years" |
| 5 | [39:00] | Protocols should be named by a checksum of the code and not a version number. | "name all protocols by something like the sha-256 or the sha-2 or md5 of the code itself not not with some silly little version number" |
| 6 | [49:54] | Bad software crowds out good, because maintaining correct software earns nothing. | "bad software crowds out good software because he can't earn any money maintaining software if it hasn't got any errors in it" |
| 7 | [51:33] | A database answer describes the past, not the present. | "that the last time you ask the database the database said he had out new dollars he might have spent half of it since" |
| 8 | [53:58] | Programs adjusted to pass their own tests make the tests worthless. | "once they've learnt to pass the test cases you're screwed basically if you don't write any more test cases" |
| 9 | [57:06] | A small UI hack needed decades to repay the time spent finding it. | "I did the cost-benefit analysis and it turned out that after 24 years she would have saved some time" |

</details>
