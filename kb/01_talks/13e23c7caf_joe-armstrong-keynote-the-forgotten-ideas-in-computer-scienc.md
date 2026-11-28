# Joe Armstrong - Keynote: The Forgotten Ideas in Computer Science - Code BEAM SF 2018
**Speaker:** Joe Armstrong | **Duration:** 49:36 | **URL:** https://www.youtube.com/watch?v=-I_jE0l7sYQ | **Captions:** auto-en | **Visual Dependency:** low | **Schema:** A | **System Regime:** Multi-regime

> **Core Thesis:** Progress in software is slow, and the ideas that matter most (small systems one person can understand, text flowing between programs, links that cannot break) were buried under bloat, lock-in and distraction, so the next generation should rebuild them at the edge.

> **Extractor Note:** The speaker names no regime. Multi-regime is an inference. The talk mixes clear rules (keep it simple, make it small), complex social systems (management, the web) and a few physical laws (data and program in the same place).

## Visual Map (Parts -> Connections -> Pattern)
```mermaid
flowchart TD
    A["Tweet asks for forgotten ideas"] -->|"yields"| B["277 replies and a 56 page PDF"]
    B -->|"sorted and shortened"| C["Short lists of 80 things in 18 categories"]
    C -->|"shows"| D["Small systems one head can hold"]
    D -->|"destroyed by"| E["Lock in and GUIs and apps"]
    E -->|"leads to"| F["A web that is easy to read and hard to write"]
    F -->|"call to action"| G["Computation back at the edge"]
    G -->|"restores"| D
```

| Conventional Assumption | First-Principles Reality | Concrete Story / Proof Anchor |
| :--- | :--- | :--- |
| Computer science advances quickly. | Progress is very slow. Fashionable novelty hides this. | The lambda calculus dates from around 1930, and lambdas reached Java only "last year or something" [11:16] |
| A big system needs an army of designers, and understanding can be split up. | If no single person understands the whole system, it should probably not be built. Hard tasks do not partition. | A new managing director at Ericsson asked who understood the entire system, and nobody raised a hand [22:50] |
| Tune the code to make it fast. | Hardware does most of the speedup, so wait for it. | Better algorithms gave a factor of six, and changing language from Prolog to C gave a factor of fifty [30:40] |
| Applications and GUIs are progress. | They lock users in and break the pipe, where one program output is the next program input. | The speaker asks how to move a file from one app to another and answers that you email it to Dropbox [33:46] |
| The web is a good model of linked knowledge. | Links are one-way, so a moved or deleted page breaks every page that points to it. A wiki keeps links inside one space. | The 404 problem, and the A and B pages where the B pages know A but A does not know the B pages [44:40] |

## Core Mechanics & Invariants
- **How the talk was built:** The speaker tweeted a request for forgotten CS ideas. It reached 236,204 engagements as heard in the captions, drew 277 replies, and became a 56 page PDF. He then sorted the data into categories and shortened the lists [16:40]
- **Shortening is the hard step:** Collecting data is easy, sorting it into categories is harder, and cutting the list is the hardest. His test for any long list is to ask what the most important thing on it is [18:13]
- **One thing at a time:** An Ericsson project manager said he could implement only one thing at a time, so a list of 20 things means one of them gets built. A teacher who hands out 20 books pushes the blame to the student, and a short list makes the teacher responsible [19:44]
- **Attack the hardest part first:** Ask what the most difficult part of the problem is and solve that. If you cannot, give up or find someone who can [23:36]
- **Nine women, one baby:** The Mythical Man-Month point is that some tasks cannot be partitioned. Splitting a one-head task across many heads with the hope of speed does not work [28:19]
- **Performance budget:** Better algorithms give about a factor of six. Changing language from Prolog to C gives a factor of fifty. The rest is hardware, a factor of 1,000 in ten years and a million in twenty [30:40]
- **Pipes:** The Unix philosophy is that the output of my program is the input to your program, so text flows across the boundary. Erlang gets the same effect because messages flow across process boundaries [33:46]
- **Computation needs co-location:** A computation can only take place when the data and the program are at the same point in space-time. A browser script that stops to ask the server can get an inconsistent answer. The fix is to send all needed data at the start, or to do everything on the server [40:01]
- **Causality:** Effect follows cause. We never know how a remote system is now, only how it was the last time it told us [40:49]
- **Small is possible:** A Forth compiler fits in 12 kilobytes, the Forth OS in 24 kilobytes, and IBM DOS was under 640 kilobytes. The old rules are to keep it simple, make it small, make it correct and fight complexity [42:22]
- **Link symmetry:** In HTML the B pages know the A page, but A does not know them. Xanadu was designed so that broken links could not exist, with no split between readers and writers, and with attribution and copyright enforced [46:14]

> **Extractor Note:** The speaker says "18 things in 80 categories" in one place and "80 things in 18 categories" in another [20:30]. The caption is garbled. This card uses 80 things in 18 categories, which he says first. The captions show no slide, so the exact list is not known.

## Failure Modes, Incentives & Boundary Conditions
- **Easy bits first:** If you take the easy parts first because you cannot solve the hard one, the project fails late instead of early, and the company loses a lot of money [23:36]
- **Understanding pushed aside:** Setting aside the parts you do not understand and planning to solve them later is "very very dangerous". At Ericsson, the managing director's question got no hands, while in the airline group several hands would have gone up [23:36]
- **Lists as a cop-out:** A long reading list protects the giver. If the student picks the wrong books it is the student's fault. A short list moves the responsibility to the giver [19:44]
- **Lock-in and complexity:** Platforms such as JVM and .NET cannot talk to each other. The speaker says a pocket device has about 2,000 times the capacity of a Cray one, yet it is so hard to program that we barely use it. Nobody reads the Terms and Conditions before clicking accept [25:09]
- **Distraction:** Notifications, open-plan offices and links break attention. He quotes Thoreau in 1854 on the penny post, and says to turn off the internet and do one thing at a time [38:30]
- **Company health decides room for innovation:** If a share price is falling there is no room for innovation, so check the balance sheet before taking a job [39:15]
- **Software entropy:** Complexity grows with time because new code is built on old code, and bad code contaminates good code. Keeping every version forever on GitHub is compared to junk DNA [40:49]
- **Hardware waiting has a limit:** The speaker says hardware gains came from gigahertz clocks and not from cleverness. The talk gives no condition under which waiting stops working [31:25]
- **Web asymmetry:** Users read passively and cannot change a page except as the programmer intended. A few companies with huge data centers dominate. Pages vanish, and there are no micropayments or attribution rights [43:08]
- **Wiki boundary:** A wiki works because links live in one space, so no link is non-existent. The speaker notes it is not controlled by one large corporation. He says new knowledge can be added, but old knowledge added again may be rejected [45:26]
- **Prototype caveat:** He calls the talk a prototype and work in progress with a lot of personal bias, and says the title may be misleading, since some ideas may be new or silly [07:20]

> **Extractor Note:** The link between "small systems" and "edge computing" is the extractor's reading. The speaker states each separately. The closing call to action is to unbreak the web and bring computation to the edge network [48:35]

## See the Matrix (3 Questions to Ask in the Wild)
1. Can any single person on the team explain the whole system end to end, and what happens when that person leaves?
2. When the plan lists many priorities, has anyone been made to name the one that gets built first, and is the hardest part being tackled before the easy parts?
3. Do the tools in your stack pass plain data between each other like pipes, or does each app lock its data in, so that one broken link or one moved resource breaks every user of it?

<details>
<summary><strong>Timestamped Evidence Ledger (Click to expand)</strong></summary>

| # | Time | Claim | Verbatim Transcript Snippet |
| :--- | :--- | :--- | :--- |
| 1 | [10:29] | Armstrong says computer science progress feels fast but is not. | "everybody thinks that advances in computer science are quick but they're not" |
| 2 | [21:16] | Wirth is quoted saying complex systems do not need armies of builders. | "the belief that complex systems require armies of designers and programmers is wrong" |
| 3 | [23:36] | Skipping the hard part makes a project fail late. | "your project will fail late rather than failing early and your company will lose lots of money" |
| 4 | [27:28] | Some tasks cannot be split across people. | "I wanna have a baby in a month okay let's get nine women" |
| 5 | [30:40] | Algorithms give a factor of six and a language change gives fifty. | "better algorithms probably gave us a factor six in performance changing the programming language going from prologue to see that gave us a factor fifty" |
| 6 | [32:57] | The Unix pipe philosophy as he states it. | "the great UNIX philosophy was the output of my program should be the input to your program" |
| 7 | [39:15] | Computation needs data and program in one place. | "a computation can only take place when the data program are at the same point in space-time" |
| 8 | [40:49] | We only know a remote system as it was. | "we know how it was the last time it told us we do not know how it is now" |
| 9 | [43:54] | HTML is asymmetric and pages disappear. | "it's non-symmetric it's easy to read difficult arrive pages get lost they just disappear" |

</details>
