# Monktoberfest 2016: Bryan Cantrill - Oral Tradition in Software Engineering
**Speaker:** Bryan Cantrill | **Duration:** 48:00 | **URL:** https://www.youtube.com/watch?v=4PaWFYm0kEw | **Captions:** auto-en | **Visual Dependency:** low | **Schema:** A | **System Regime:** Complex

> **Core Thesis:** Software outlives its authors, so the intent behind code must be told as narrative, in comments and recordings, because young engineers want to honor that intent and cannot recover it from the code alone.

## Visual Map (Parts -> Connections -> Pattern)
```mermaid
flowchart TD
    A["Oral tradition is deep in humans"] -->|"carries skills and values"| B["Early software tradition mostly lost"]
    B -->|"some stories get written down"| C["Oral literature such as Mel"]
    C -->|"video and links make it viral"| D["Tradition travels with full authority"]
    D -->|"every source base holds narrative"| E["Code survives its authors"]
    E -->|"future engineers want the intent"| F["Comments carry the why"]
    F -->|"recorded intent shapes values"| A
```

| Conventional Assumption | First-Principles Reality | Concrete Story / Proof Anchor |
| :--- | :--- | :--- |
| Code explains itself, or the authors are not expected to explain it. | The authors often do not understand it either, and unexplained code is code that its authors do not understand. | The comment saying readers are not expected to understand a context-switch routine. The authors hit a subtle issue and ripped the code out in seventh edition. [36:24] |
| Rewriting is easier than reading, so nobody needs the original author's reasoning. | Code can survive its author as an opaque artifact that others cannot decode, and the cost lands on the next maintainer. | A man page formatter was ported to C in 1975, its author died in 1977, and a later engineer chose to rewrite it from scratch. [34:50] |
| Young engineers do not care about the intent of older engineers. | Young engineers want to venerate older engineers and abide by their intent, if the intent is told to them. | The debate over a missing logical xor operator, settled by a letter from the original designer. [40:16] |
| Early software history is documented well enough to learn from. | Much of the early tradition was never passed down because software was held in low regard and was proprietary. | Language H, which every program began with chapter one and ended with the keyword obey. The speaker does not know if any of it still runs. [06:16] |
| Telling a story must be done person to person, so reach is limited. | A link delivers the exact same story with all its force, so tradition now spreads at internet scale. | A Rails blog demo uploaded on November 7th 2005, seen by only 300,000 people yet seen as the start of a new era. [25:35] |

## Core Mechanics & Invariants
- **Oral tradition as a survival mechanism:** Humans spread skills to the Arctic and Easter Island essentially without writing, by talking and listening. The speaker calls this very deep in the animal brain and says people use it to preserve cultural values and to convey skills. [01:39]
- **The playground test:** A rhyme learned from a seven-year-old or eight-year-old survives from generation to generation in that substrate. The speaker says it emerged in the 60s and that army brats were hypothesized as the vector, and that it cannot be eradicated. [03:56]
- **From tradition to literature:** When oral tradition is reliable and conveys a real narrative, folklorists call it oral literature. The speaker applies the term to written-down material that was meant to be spoken and heard. Usenet is where software oral literature exploded. [08:34]
- **The story of Mel as the epic:** A true story about a programmer at a company called librascope that made an LGP 30, a drum based machine. He was porting a blackjack program to the Royal Precision RPC 4000 and was told to let the customer win. A bug made the computer always win. The writer found a beautiful optimization by Mel. The speaker calls it the Iliad of software. [15:32]
- **One plus one addressing on a drum machine:** Everything is stored on a drum moving at a fixed velocity. Each instruction embeds the address of the next instruction, so every instruction has an embedded go-to. Instructions take a variable time to execute, so the next address must be placed where the drum arrives when the instruction finishes. An optimizing assembler generates that addressing and can change performance hugely. [14:00]
- **The second classic:** Soul of a new machine is the Odyssey, because its main figure deliberately tortures his team and is a complicated figure. The speaker says it remains relevant today. [17:52]
- **Viral distribution:** A video link gives the next person the exact same story, with the force and authority of the original. The speaker says what goes viral is the oral tradition. [27:06]
- **Source base as a city:** A source base holds origin narrative, narrative of struggle, conflict, rewrite, success and failure. These narratives transmit the values of the source base, and in the open source era they are open too. [31:44]
- **Code comments as tradition:** The best comments explain what is happening and also give the narrative of why. Comments live with the code but do not affect its correctness, so they are a free body of literature tucked in with the code. [43:21]
- **Dated anchors in the unix lineage:** The speaker says the source base he works in began in August 1973, and he was born in December 1973. The 1975 port to C and the 1977 death of the author gave code that still runs when a user types man. [33:19]
- **The scar tissue comment:** A bug in someone else's code took a week of intense work with Jeff Bonwick. The comment they left says you think this is cheesy, let's see you do better. Almost 15 years later, nobody had done better. [42:34]

> **Extractor Note:** The auto-captions garble several names. "Joe osana", "Ed nather", "Brian kernigan", "Tracy K", "Roger fauler" and "Doug millroy" are quoted as heard. The speaker's own date for the Mel post is uncertain, so the card gives none. The caption "optimizing assess" is heard as the optimizing assembler, because the speaker later says "optimizing assem".

## Failure Modes, Incentives & Boundary Conditions
- **Proprietary silos lose the tradition:** In the 90s the speaker says proprietary software was at a local maximum, and the oral traditions lived on proprietary islands, even in small open source communities. A mailing list of complaints was later found in discovery in a court case between Microsoft and Netscape. The material existed, but it was locked away or lost. [19:22]
- **Original intent can be wrong:** The speaker held that a missing logical xor was a mistake. Another engineer held that anything missing was missing on purpose. The answer from the designer said the shortcut evaluation of logical and and logical or does not help for xor, because both sides must be evaluated no matter what. The speaker says this shows original intent can be wrong, and also that people care about intent. [39:30]
- **Authors who leave:** If the author dies or leaves, the code stays and the reasoning is gone. A later engineer found it easier to write the code from scratch than to work out what the author had done. [34:50]
- **A language with no stated intent:** The speaker calls JavaScript the failed state of programming languages and says it has no constitution, because its creator never wrote a book about his intent. [41:01]
- **Overload from abundance:** Because everybody can consume everybody else's oral tradition, the tradition suffers from overload. The speaker asks which of it a person should consume, and says the conversational kind passed from one engineer to another is at risk. [30:10]
- **Comments have a limit:** Comments allow broad artistic license, but within reason. The speaker gives a warning about putting Elvish in a comment. [44:09]
- **Old textbooks do not all transfer:** The speaker calls the mythical man month very waterfall and tied to system 360. He says some nuggets carry into the modern era, and a lot does not make sense, and he disputes the idea of second system syndrome. [07:48]
- **Unrecorded history is unrecoverable:** Early computers were called counting machines, software was held in low regard, and much of the early work was proprietary and not passed down. The speaker says he would spend a single question on whether any language H code survives. [07:01]
- **Recording lowers candor and raises stakes:** The speaker gave a talk at Google without realizing the camera was running. It was later viewed by tens of thousands of people. He says he would have done things differently if he had known. [27:52]

> **Extractor Note:** The talk gives no data on how often comments reduce rewrite cost. The links between comments, rewrite cost and hiring outcomes are the speaker's argument from stories, not measured results.

## See the Matrix (3 Questions to Ask in the Wild)
1. Which parts of this codebase can no current team member explain, and does a comment next to each part say why it exists and what was tried before?
2. When a veteran leaves the team, where do the reasons for their old decisions live, in comments, recordings or design notes, or only in their head?
3. Does a new hire see our values in something recorded, such as a talk, a long comment or a written history of past fights, before they accept the job?

<details>
<summary><strong>Timestamped Evidence Ledger (Click to expand)</strong></summary>

| # | Time | Claim | Verbatim Transcript Snippet |
| :--- | :--- | :--- | :--- |
| 1 | [14:00] | Each instruction on a drum machine carries the address of the next one, and the timing of execution is the reason. | "every instruction has an embedded go-to now there's a very good reason for that because instructions take a variable length of time to execute" |
| 2 | [27:06] | A shared link gives the next person the same story with no retelling loss. | "you don't have to try to tell it in the same way they're getting exactly what you got" |
| 3 | [31:44] | Open source makes the narratives of a source base open too. | "now that these things are open source these narratives are open as well" |
| 4 | [34:50] | A later engineer chose to rewrite the code from scratch because decoding the original was harder. | "it was easier to write something from scratch than it was to figure out what osana had done" |
| 5 | [36:24] | The not-expected-to-understand comment meant the reader could skip it, as a note that it is not on the exam. | "it was actually written to say uh this is like not on the exam" |
| 6 | [36:24] | The speaker holds that failing to explain something means failing to understand it. | "if you can't explain it you don't understand it" |
| 7 | [37:58] | The speaker's argument that logical xor differs from logical and and logical or on short circuit. | "obviously logical and can short circuit logical or can short circuit logical xor can't short circuit" |
| 8 | [38:45] | The reply attributed to the designer says both sides must be evaluated for xor. | "shortcut evaluation guaranteed for logical or and logical an doesn't help both sides have to be evaluated no matter what" |
| 9 | [43:21] | The speaker states the thesis that comments are oral tradition. | "I think code comments are oral tradition uh and uh if you look at the best comments" |

</details>
