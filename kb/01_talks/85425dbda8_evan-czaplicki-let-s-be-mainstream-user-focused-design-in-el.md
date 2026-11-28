# Evan Czaplicki - Let's be mainstream! User focused design in Elm - Curry On
**Speaker:** Evan Czaplicki | **Duration:** 58:23 | **URL:** https://www.youtube.com/watch?v=oYk8CKH7OhE | **Captions:** auto-en | **Visual Dependency:** low | **Schema:** A | **System Regime:** Complex

> **Core Thesis:** Typed functional languages stay small because they chase maintainability and ignore the usability and messaging that front-end JavaScript programmers need, so the way to win is to design for those programmers from day one: gradual learning, direct words, a welcoming culture, minimal features and tools that only the language's invariants make possible. [12:32]

> **Extractor Note:** The auto-captions render the speaker as "Evan Tuplici", and the title gives Czaplicki. The talk draws the usable and maintainable axes as a slide. The captions give the axes in words only, so exact plot positions are not recoverable.

## Visual Map (Parts -> Connections -> Pattern)
```mermaid
flowchart TD
    A["JavaScript code bases of 50000 lines break three features per new feature"] -->|"creates a crisis point"| B["Front-end programmers decide the next era"]
    B -->|"set the target"| C["Reach the corner with ML level maintainability and JavaScript level usability"]
    C -->|"is pursued through"| D["Gradual learning, direct words, culture, minimal features, tooling"]
    D -->|"works because of"| E["Invariants such as immutability and managed effects"]
    E -->|"allow"| F["Tools other languages cannot build"]
    F -->|"feeds back"| B
```

| Conventional Assumption | First-Principles Reality | Concrete Story / Proof Anchor |
| :--- | :--- | :--- |
| Typed functional languages are rare because the idea is not good enough or the world has not noticed. | They arrived at each earlier transition and solved the stated concerns, but they "didn't connect and didn't make it big". The speaker's rough theory is self-destructive behavior in the community. | ML in 1973 (C was 1972), Standard ML in 1990 (Java was 1995) and OCaml in 1996 (one year after Java) all existed in time. [06:23] |
| To fix adoption, make the ML-family languages easier to use. | That moves a small set of users to a place they do not necessarily want to go. The goal is to get JavaScript to the maintainable and usable corner, which gives different design decisions. | The speaker calls the move of ML languages "a trick" and says to focus on what a JavaScript programmer needs. [12:32] |
| A precise technical term is the best way to pitch a feature. | Each term the reader must look up loses a share of readers. A term that maps to a daily JavaScript problem connects at once. | "Pure function" needs several jumps, while "stateless function" ties to state, which JavaScript programmers know often causes issues. [21:48] |
| Users must learn monads before they can use monadic code. | They can use the pattern first and learn the general name later. | Teaching addition through group theory for two apples is the speaker's picture, and the speaker says about 95% of people are better served by saying two. [26:29] |
| A fancier feature set gives a better language. | A minimal solution is often enough, and a simpler foundation gives simpler code in practice. | A list of counters, where counters can be added and removed, was solved without FRP machinery and became the Elm architecture. [36:27] |

## Core Mechanics & Invariants
- **Two axes define the map:** "Usable" is the time to get from a novice level to a product you can show your friends. JavaScript sets the benchmark, with a web page in five minutes or an hour even for a total beginner. Java scores higher on maintainability and lower on usability, because of learning time and install and setup time. [08:41]
- **The target corner:** ML-family languages such as Haskell and OCaml sit at the top of maintainability but are low on usability. The speaker needed about a year before feeling good at Haskell, with setup taking a couple of days. The goal is maintainability at that level with a start "in an hour or in five minutes". [11:47]
- **Gradual types are not the speaker's answer:** Microsoft and Google bet on adding types to JavaScript as a program grows. The speaker asks what the endgame is when a program is fully typed and whether that makes Java again. [10:14]
- **Five design areas:** Gradual learning, communication, culture, usage driven design and tooling. The first three are not strictly technical, yet they affect the technical decisions the speaker makes. [14:07]
- **StartApp step by step:** The program gives StartApp three things: an initial model (zero), a view that generates HTML (a div with a button, the number and another button), and an update that increments and decrements. A Swift programmer at WWDC added a reset button about 2 minutes in, by copying the pattern and without a tutorial. [16:24]
- **The monad replaced by andThen:** The promises library in JavaScript has a function called then. Elm gives `andThen` the plain description "give us a maybe and give us a call back". The example turns text into an integer and then into a valid month. If the first step succeeds the chain continues, and if it fails the chain fails. [28:02]
- **Obvious names:** Tools have literal names: Elm make builds, Elm package packages, Elm markdown does markdown. The contrast is Microsoft, where everything had a three-letter abbreviation. [29:34]
- **Usage driven design loop:** Start with a minimum viable solution. Watch for concrete issues in practice. If they appear, bring the information back and make the solution a little more powerful. The speaker says the minimal solution is often enough. [35:41]
- **Static signals to the Elm architecture:** Values flow through an Elm program in a fixed way that cannot be reconfigured. FRP people doubted that a list of stateful counters could work. The minimal answer was a module with a model (an integer), an update to increment and decrement, and a view. The list module imports counter and calls initialize, update and view. The pattern was starting to appear in ClojureScript and React code. [37:12]
- **JSON decoders as explicit values:** A decoder states fields and their types, for example a name field that is a string and a list of aliases that is a list of alias decoders. A decoder is not tied to one type, so five decoders can cover several document formats. No type classes are needed, and the code could be generated from the type declaration. [40:18]
- **Invariants buy tools:** Elm is immutable and has managed effects, so effects do not happen arbitrarily. Elm competes with Dart and TypeScript, which have teams of 20 or 50 people, so it must offer what those languages cannot do at all. [41:04]
- **Package diff and semantic versioning:** Running diff on two versions of a package lists the changes, for example that call span and row span now take an int. The tool then classifies the release as major, minor or patch, so every released package follows the rules. [42:36]
- **Error messages as design:** One message says that the record is missing the field age. The speaker wants to move the relationship with the compiler from adversary to assistant. [44:54]
- **Tasks mirror promises:** Elm tasks map one to one to JavaScript promises and fill the role of the IO monad without the concept. [56:32]

## Failure Modes, Incentives & Boundary Conditions
- **The pitch funnel loses readers at each jump:** A reader who sees "pure function" may move on at once, may look it up on Wikipedia and then judge it irrelevant, and only a smaller fraction continues. The speaker's rule is to leave nothing to the imagination and avoid four mental jumps. [21:48]
- **Abstract pitches miss the reader who glances:** For "advanced purely functional programming language" the reader asks if advanced or purely functional fits code they already have. People at an early stage do not have time to spend six months learning why it is a good idea. [19:28]
- **Early emphasis on a concept can confuse:** The speaker says the monad concept is not unimportant, but it is emphasized very early and very emphatically, sometimes in a confusing way. Saying "the state monad" or "the IO monad" makes the noun monad sound like a physical thing. [27:14]
- **Feature timing changes the outcome:** A language lives 20 or 30 years. A feature in the first year shapes the whole culture. The same feature in year 15 becomes an advanced feature for advanced users. Type classes are the example: a feature for JavaScript programmers when absent and a travesty for Haskell programmers. [38:44]
- **Giving away simplicity has a price:** The speaker says to do it only for a very good reason and to know the trade-off. [41:04]
- **Compact layout creates avoidable maintenance work:** The compact layout fits a slide or two columns of a paper. A longer case then forces a choice to move all cases or leave them, which is a maintenance problem that did not need to exist. [34:55]
- **Culture follows the event format:** A talk with listeners gave a relatively elite group of 20 or 25 people, and the speaker says it tries to make them more elite. A hackathon on a concrete project changed the makeup of attendees dramatically. [30:22]
- **The speed claim is a long-term hope:** The speaker wants Elm to run faster than JavaScript from a theoretical foundation. This is a huge engineering project. Compiling to asm.js or web assembly needs a garbage collector. [46:27]
- **Scale is not proven:** The largest example named is a part of No Red Ink where people answer 2.5 million questions a day. The speaker says Elm does not have JavaScript scale, which means tens or hundreds of thousands of lines, yet. [51:56]
- **Few production users:** The speaker knows of three companies that use Elm for sure and says no massive app exists yet in production. An expected adopter was in the middle of a rewrite from Flash to JavaScript, which delayed things. [54:59]
- **The advice does not carry over to every language:** The speaker does not say all ML-family languages must make these choices. The advice is to ask who the user is and to set messaging so people know what they get. [54:13]
- **Open doubts:** The speaker is unsure about syntax inspired by Haskell and OCaml. It may be right in five years, but making it more familiar could help today. The speaker also says that adoption may be random, and that acting on a different theory does not hurt then. [48:45]

> **Extractor Note:** The 95% figure, the claim that adoption looks random and the "advanced users" effect of feature timing are the speaker's opinions and experience. The talk shows no measurement for them. The captions garble several names: "Llo Pandandy" for the author of the time travel debugger, "Scola" for Scala, "Okamel" for OCaml, "ElmHL" for Elm HTML, "LHTML" for Elm HTML and "prei" for an employer name. The caption "Herman to is over 50" for the error message example is also garbled.

> **Extractor Note:** The part 1 text ends at [45:41] with "based on the design of Elm, we can be", and part 2 starts at [46:27] with "faster than JavaScript". The sentence is continuous, so the transcript has no gap there.

## See the Matrix (3 Questions to Ask in the Wild)
1. How long does a newcomer to your language, tool or platform need to go from nothing to a thing they can show a friend, and can you measure it against the JavaScript benchmark of five minutes to an hour?
2. When you read your own pitch, README or docs, how many mental jumps or look-ups does a busy reader need before the first sentence maps to a problem they have today?
3. For each power feature in your system, did a concrete problem in practice force it in, or did someone add it first and wait for uses, and what would the simpler foundation have produced?

<details>
<summary><strong>Timestamped Evidence Ledger (Click to expand)</strong></summary>

| # | Time | Claim | Verbatim Transcript Snippet |
| :--- | :--- | :--- | :--- |
| 1 | [04:05] | Large JavaScript code bases break existing features when new features are added. | "in this place where when they add a new feature, they're going to break three" |
| 2 | [08:41] | Usability is defined as time from novice to a showable product. | "time it takes to get from a novice level to actually a product that you can show your friends" |
| 3 | [12:32] | The target is to move JavaScript to the good corner, not to move ML-family users. | "the thing you want to do is actually get JavaScript to this f this nice place" |
| 4 | [15:39] | StartApp needs only a model, a view and an update function. | "I have start and I give it a model, a way to view that model and a way to update that model." |
| 5 | [21:48] | A term tied to daily JavaScript pain connects better than "pure function". | "JavaScript programmers have state. They know that it often causes issue." |
| 6 | [28:47] | Monadic patterns can be used without learning the general pattern first. | "you don't have to understand the general pattern to be uh get up to speed and use this kind of thing" |
| 7 | [31:08] | A hackathon style meetup changed who attended. | "just by sort of changing the focus of the meetup, you change the makeup of the community, right?" |
| 8 | [40:18] | A simpler language foundation gave simpler code in practice. | "the overall observation here is that uh simpler foundation produces simpler code in practice" |
| 9 | [41:51] | Package diff reports API changes and drives semantic versioning. | "we can run diff and it'll say, hey, these two things were added and we changed call span to take an int" |
| 10 | [46:27] | Invariants are the stated competitive advantage. | "the message here is that like invariants are Elm's competitive advantage" |

</details>
