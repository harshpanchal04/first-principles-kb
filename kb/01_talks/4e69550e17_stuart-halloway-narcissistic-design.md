# Stuart Halloway - Narcissistic Design
**Speaker:** Stuart Halloway | **Duration:** 37:15 | **URL:** https://www.youtube.com/watch?v=LEZv-kQUSi4 | **Captions:** auto-en | **Visual Dependency:** low | **Schema:** A | **System Regime:** Complex

> **Core Thesis:** Delivered as satire: each common habit (setters, APIs over data, DSLs, static typing across boundaries, update in place, leaning on context) pushes complexity onto neighbours, and the talk shows how to read each habit as a way to make everyone else depend on you.

> **Extractor Note:** The whole talk is ironic. The speaker states the opposite of his real advice, for example "avoid persistent data structures". The card keeps his ironic wording where it carries the mechanism and names the reversed meaning in the same bullet. The reversal is my reading of his tone, not a sentence he says outright.

> **Extractor Note:** Auto-caption terms heard wrong. "o" is most likely OO, object orientation. "Closure" is most likely Clojure. "toobi" is most likely the TIOBE index. "Eden freshen hessen" is most likely EDN, Fressian and Hessian. "Bon" is most likely BSON. "cryo" is most likely Kryo. "protuff" is most likely protobuf. "ORS" and "OMS" are most likely ORMs. "ice DSL" is most likely nice DSL. "easy check" is unclear. The slides are not in the transcript, so every slide description below is inferred from his spoken words.

## Visual Map (Parts -> Connections -> Pattern)
```mermaid
flowchart TD
    A["Mutable setters and update in place"] -->|"no valid state to reason about"| B["Neighbours cannot reason about your parts"]
    B -->|"they must ask you"| C["Coordination requirements grow"]
    D["DSL first, API second, no information model"] -->|"strings and context needed"| C
    E["Static types and language semantics on the wire"] -->|"every intermediary must know"| C
    C -->|"sets like concrete"| F["Only you can handle the knot"]
    F -->|"rewards the next round of the same habits"| A
```

| Conventional Assumption | First-Principles Reality | Concrete Story / Proof Anchor |
| :--- | :--- | :--- |
| Setters are harmless and everyone agrees on them. | A constructor ends in a moment where the object is valid. A setter removes that guarantee, and it breaks the interface the object implements. Composed setable objects cannot be reasoned about. | The iFly interface that lets airplanes, ducks and poodles all claim to fly, and the "red arrows" of outbound references in the help circle diagram [04:48] |
| An API is a better offer to users than raw data. | Data is decoupled in time and in language, and it is effectively immutable once made. An API couples the caller to a running program and a language. | The JUnit XML test report, set against the JUnit annotated empty class "used only as a holder for the above annotations" [06:20] |
| Strict static typing across subsystems makes the system rigorous. | Types specified so exactly that every intermediary must know them make every intermediary a failure point. The web scaled while dynamically typed. | The red producer, blue consumer and many intermediaries picture, plus the 50 different documented failure types whose only mitigation is to give up [14:50] |
| Update in place is the natural design for software. | It suits a world of expensive memory, slow storage and precious machines. It makes sharing, distribution, concurrency and caching hard. | A git repository keeps full history or parallel histories and is not update in place [27:14] |
| An ORM or a build tool is a convenience for developers. | Both stack setters, API over data, DSL over API, always connected, new abstractions for information, update in place and leaning on context. | ORMs and build tools, built by developers who were their own stakeholders, "free time agile" [34:52] |

## Core Mechanics & Invariants
- **Goal of narcissistic design:** make your code complicated so the complexity floats downstream and upstream from you. The result is a knot of application around you that only you can handle. He names two senses: think only about yourself, and ask only whether things work in your favourite language and tools [00:55]
- **Constructor as a point in time:** in Java an object is published when its constructor returns. The constructor puts the object in a good state at that moment. He says there are few places in Java that give a model of time and this is one [03:15]
- **What setters break:** once setters exist the constructor no longer guarantees validity. They also undermine interfaces, because an object I depend on may be set to a value that makes me stop implementing my interface correctly [04:01]
- **Composition makes it worse:** if any outbound reference, any reference to containers, or any internal reference exists inside the object graph, you cannot know whether the object that is asking for help is in a sound state [04:48]
- **API over data, mechanism:** the XML result of a JUnit test is produced and handed off later. It is temporally decoupled, language decoupled and effectively immutable, so people can build on it. The ironic goal is the reverse on all three: be temporally coupled, speak the same language, mutate things [06:20]
- **Layering order he gives:** good design is a big solid information model, then maybe an API on top, then maybe a nice DSL. The ironic version is the DSL first, an API only as back-fill, and an information model never documented [07:52]
- **SQL as his example:** a powerful DSL with no API or information model you are allowed to reach, so building queries means mashing strings together [08:39]
- **JVM class file format:** an information model that says in data what Java classes look like, treated mostly as immutable. He calls it a point of simplicity for leverage and reuse, and says a mutable getter and setter API on top can undo it [09:27]
- **Information comes in a few shapes:** scalars such as numbers, booleans and characters, plus sequences, arrays, maps and sets. Wrapping them in beans stops callers using existing collection libraries, and he says the code base becomes an order of magnitude larger [12:31]
- **Encapsulation as protection from change:** information is already an abstraction, so the argument has no stopping point. You could encapsulate the encapsulations, and so on without limit [13:18]
- **Tests widened past the contract:** the documented contract covers input X only. Unit tests then add behaviour for Y and Z, such as 700 flavours of abort, which makes the suite less useful [16:22]
- **Language semantics on the wire:** the idea that inspired the title. My language semantics become your language semantics [16:22]
- **JSON mechanism:** JSON has no distinct type for names, none for dates separate from strings, and no set type, only lists. If APIs return raw JSON, every user writes their own date converter [20:20]
- **Example-based test anatomy:** setup, inputs, execution, output and validation can each be decoupled. He describes a library with an explicit input model, input generation from programs, an execution engine, outputs recorded in a database, and property-based validation [22:37]
- **Update in place, assumptions and costs:** it follows from expensive memory (a few kilobytes), expensive and slow storage on cassette reels, and precious machines. It makes sharing, distribution and concurrent access hard, forces eager access, and forces cache coherence [25:42]
- **Three uses of mutability:** model the substrate (real RAM), implement specific algorithms, and implement a model of time. OO as typically used gives none of the time-model answers, such as what happened before, at the same time, parent or descendant [28:00]
- **Context mechanism in ActiveRecord:** the table a Song class lives in, and the connection it uses, are known only from context, not stated in the code [30:18]
- **Coordination summary:** the flow of complexity shows up as stateful conversations, a need to get back to me, and single sources of truth. Update in place forces you to go to the place [36:24]

## Failure Modes, Incentives & Boundary Conditions
- **Obviousness limit:** the speaker says the pattern fails if you are too obvious. Buzzword, standards-compliant code that is a complicated mess earns you the label of hero [02:28]
- **Too many layers get noticed:** he says people are likely to figure you out if you stack encapsulations on encapsulations, so he advises sticking to the industry standard single layer [14:04]
- **Checked exceptions and error taxonomies:** lots of exception types, each thrown and caught very specifically, give 50 documented failures with one mitigation, which is to give up [14:50]
- **Order-dependent DSL setup breaks on upgrade:** in his ActiveRecord example, a stack of workarounds for two databases stopped working on upgrade because the order of setup steps matters and the order changed. Under the DSL is a mutable imperative implementation [31:03]
- **Cascade into other tools:** needing more than one database moves the work into the build tool rake, which is another DSL, and the connection-pooling behaviour then depends on how establish connection is called [32:34]
- **Counter-example to his own target:** he says ActiveRecord is actually really good, and the problems have been sorted out. It got there by being DSL first and information model later, with the model back-filled [32:34]
- **Incentive to avoid change:** nobody gets fired if the test suite passes. He says the tendrils of complexity then turn to concrete, and you are never out of a job [36:24]
- **Stakeholder blind spot:** ORMs and build tools were designed by developers who were also the stakeholders. Free time agile means only small incremental improvements and no time to sit down and design [35:37]
- **Hard limit on the satire's advice:** purely functional programs would be simple, which he says he does not want in this talk. He lists the narrow places where mutability earns its keep [26:28]

## See the Matrix (3 Questions to Ask in the Wild)
1. If I read the data one component hands to another, can I use plain maps, sequences and sets directly, or must I first learn a bean, class or custom type that wraps them?
2. When one component fails or changes its order of setup, which neighbours break, and does anyone in the team know why without asking one specific person?
3. Is the information model behind this DSL or API written down in data, or can users only learn it from examples, Stack Overflow answers and trial and error?

<details>
<summary><strong>Timestamped Evidence Ledger (Click to expand)</strong></summary>

| # | Time | Claim | Verbatim Transcript Snippet |
| :--- | :--- | :--- | :--- |
| 1 | [00:55] | The aim is complexity that spreads to neighbours in both directions. | "complicated in such a way that the complexity floats Downstream and Upstream from you" |
| 2 | [03:15] | The end of a constructor is the moment an object is published. | "it creates this beautiful red line at the end of The Constructor right when your Constructor returns you are published" |
| 3 | [06:20] | A produced XML report is immutable, so others can build on it. | "the XML report is effectively immutable once it's made so people can build things on it" |
| 4 | [08:39] | SQL is his example of a DSL with no reachable API or information model. | "amazingly powerful DSL under which there is no API or information model that you're allowed to get to" |
| 5 | [14:50] | Over-specific static types force every intermediary to know the data. | "you specify it so exactly that every intermediary has to know about it or they will fall over" |
| 6 | [18:44] | The ironic serialization criterion is convenience from one's own language. | "your Criterion for picking your serialization approach should be whatever is easiest from my language" |
| 7 | [20:20] | JSON lacks types for names, dates and sets. | "there's no distinct type for dates separate from strings and there's no distinct collection type for sets there's only lists" |
| 8 | [27:14] | Git is mutability used to model time, with history kept. | "git maintains the full history or even multiple parallel histories of things that have happened in your application" |
| 9 | [31:03] | A DSL setup broke on upgrade because step order changed. | "the order in which things happen in setup matters and the order changed" |
| 10 | [36:24] | The closing incentive: entrenched complexity secures your job. | "once that thing turns to concrete you you will never be out of a job" |

</details>
