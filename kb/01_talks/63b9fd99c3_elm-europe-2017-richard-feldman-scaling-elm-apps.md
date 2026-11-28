# Elm Europe 2017 - Richard Feldman - Scaling Elm Apps
**Speaker:** Richard Feldman | **Duration:** 59:51 | **URL:** https://www.youtube.com/watch?v=DoA4Txr4GUs | **Captions:** auto-en | **Visual Dependency:** low | **Schema:** A | **System Regime:** Complicated

> **Core Thesis:** An Elm app scales by building, discovering patterns, and refactoring, and the key tactic is narrowing function types so less must be held in your head, using the simplest API and a single source of truth instead of object-style communication.

## Visual Map (Parts -> Connections -> Pattern)
```mermaid
flowchart TD
    A["Build more stuff"] -->|"after enough code"| B["Discover patterns"]
    B -->|"drives"| C["Refactor"]
    C -->|"feeds back"| A
    C --> D["Organize with names and helpers"]
    C --> E["Narrow types"]
    C --> F["Share code with helpers and map"]
    E -->|"less to keep in head"| G["Faster debugging"]
    F -->|"simplest API"| E
```

| Conventional Assumption | First-Principles Reality | Concrete Story / Proof Anchor |
| :--- | :--- | :--- |
| Splitting a big view into helper functions makes the code easier to hold in your head. | Helpers with the same arguments as the original only organize. Narrowing what each function accepts is what shrinks what you must remember. | The 714-line view became view header, view body and view footer, but all three still took the whole model until the header was narrowed to a user and an Int for notifications [09:15] |
| Grouping model fields with comments or nested records reduces complexity. | Comments leave the field count unchanged. Nested records add fields and nested updates. Extensible records give the narrow function without changing the data model. | The model stayed at 36 fields with comments and grew to 38 with nested records, while the extensible record version needed no model change [20:01] |
| Duplicated logic in update is best removed by calling update again. | A recursive call couples two branches, so a later change to one silently changes the other. A helper function shares code without coupling. | The hide menu click got an analytics flag, and submit form then set it too on every form submission [33:04] |
| Scaling a UI means reusable objects that hold local state and talk to parents. | Elm has no objects, so one source of truth in the model is simpler and makes some bugs impossible to represent. | Two dropdowns open at once, and the speaker's screenshot of a react Redux example with two tabs selected [53:45] |
| An update function must have the exact type that the program expects. | Update is only a function. It can return extra values, and only the top level must match the expected shape. | The signup form update returned a three tuple with new state, command and an is visible flag, which handled the cancel button [44:33] |

## Core Mechanics & Invariants
- **The cycle:** Build more stuff, look at what you built, discover groupings, refactor based on the discoveries, then start again. Building only will leave you with a mess [00:52]
- **Three scaling problems:** Code gets harder to find, code gets too big to fit in our heads, and code gets duplicated if we are not careful [01:37]
- **Organization by comment or helper:** A long view can be split by comments or by view header, view body and view footer. The speaker counts 127, 349 and 238 lines moved, plus extra lines for the function overhead, and still calls it a net win [03:53]
- **Guarantees first:** The speaker does not spend much time on how to organize the app. They think about what guarantees to create, and the organization follows from that [06:11]
- **Low-risk refactors:** Renaming modules is low risk because once it compiles again it works again. Narrowing arguments is the same form, for example replacing model.username with an argument called username [10:48]
- **Narrowing view:** Header takes a user and an Int for notifications. Body may need the whole model. Footer can stop being a function, because it is only links and a copyright notice [10:02]
- **Narrowing update:** An 812-line update is split into helpers. These first take message and model, then take only a string and a user, a date and a list of entries, or a user and an article. Return types shrink too, for example a user instead of the whole model and a command [12:20]
- **Debugging effect:** When model.photos is emptied, the narrowed calls set email, format dates and set author cannot be the cause because their types never mention photos. About 812 lines reduce to about 270 to inspect [14:38]
- **Splitting message:** A feed message type is a subset of the page message. Update feed takes a feed message and the model and returns a model with no command, which shows that feed cannot run commands. The view then composes with the feed message constructor or uses html.map [16:11]
- **Where lines are drawn matters:** Subdividing in a poor place makes things smaller but not nicer. The tomatoes picture shows lines that cut across what belongs together [18:30]
- **Nested record cost and payoff:** Nesting contact and address records adds 2 fields, forces model.contact.email and forces nested updates. The payoff is a function such as alter address that takes a string and an address and returns an address, plus an address message and an update address [21:31]
- **Extensible record trick:** Define address as an extensible record with street, city and country. The same narrow function accepts a whole model and returns a model, with identical guarantees and no change to the data model [24:37]
- **Reuse by helper:** A full name function takes a user and returns first name plus a space plus last name, so a change is made in one place [30:01]
- **Reuse APIs, simplest first:** A subscribe button can be plain HTML message. A badge is a function from user. A checkbox takes a to message function, a Boolean and returns HTML. The custom div checkbox keeps the same API with a different implementation [36:56]
- **Big reusable widget:** A signup form with four message handlers in a config record gives its own message type, its own update, html.map in the view and command.map in update. This collapses four messages and four update branches into one each [42:16]
- **Extra information upward:** A cancel button needs the page to know visibility, so form update returns new state, command and is visible. There is no parent child channel, only a returned value [43:47]
- **Single source of truth:** Store which dropdown is open as a maybe dropdown ID, so zero or one are open and the multi-open bug cannot be represented [54:31]

> **Extractor Note:** The captions render the speaker's SPA example as "LM Spa example" at [04:39], and the alter functions as "alra address". These are garbled auto-caption terms, read here as the speaker's Elm SPA example and alter address. The name "nored Inc" at [04:39] is quoted as heard.

> **Extractor Note:** The slide content is not in the transcript. Function signatures such as the alter address type are reconstructed only from the speaker's spoken description.

## Failure Modes, Incentives & Boundary Conditions
- **Organization alone does not reduce load:** Comments split the model into contact and mailing address parts, yet 36 fields remain 36 fields, so nothing is kept out of your head [19:15]
- **Narrowing is not always possible:** The body often needs the whole model, so there may be nothing to narrow there [10:02]
- **Rearranging state is riskier than renaming:** Renames are prone to just work once they compile. Refactors that rearrange state or change how things interact do not have that property [05:25]
- **Nested records have three costs:** The model grows from 36 to 38 fields, access needs model.contact.email, and updates must be nested. Adding lenses to fix these is the next trap, and the speaker recommends not creating the problems [27:43]
- **Extensible records have a stated purpose:** They restrict arguments and are not for data modeling [26:56]
- **The model cannot really shrink:** It holds all application state. Cutting state probably means cutting features [28:29]
- **Recursive update calls couple branches:** Reusing hide menu by calling update from submit form means any later change to hide menu also changes submit form [32:17]
- **Perverse analytics example:** After adding the click flag for hide menu, every form submit records a hide menu click, so the data says people use the button all the time [33:04]
- **Config-record APIs spread cost:** A four-field config needs passing at every view call, four extra messages on every page and four extra update branches [40:45]
- **Object-style local state allows impossible states:** Each dropdown owns an open flag, so two can be open although only one may be open by the business rule. The speaker saw two tabs selected in a react Redux example without hunting for it [52:59]
- **Object mindset works against narrowing:** Giving every reusable piece the same model, view, update shape broadens the types in each case and adds functions only to fit the paradigm. Simplification and broadening work at cross purposes [56:51]
- **Line count is a weak signal:** The 714-line view is a sign that things may want organizing, not proof of a problem [02:23]

## See the Matrix (3 Questions to Ask in the Wild)
1. When a bug appears in one field of shared state, can you rule out most functions by reading their type signatures alone, or does every helper receive the whole model?
2. Where a team splits a big structure with comments, folders or nested containers, does any function now accept less than before, or did only the layout change?
3. When two features share logic, do they share it through a helper function, or does one trigger the other's handler so that a change to one silently changes both?

<details>
<summary><strong>Timestamped Evidence Ledger (Click to expand)</strong></summary>

| # | Time | Claim | Verbatim Transcript Snippet |
| :--- | :--- | :--- | :--- |
| 1 | [06:11] | Organization should follow from guarantees, not the other way around. | "not to think about organization but rather to think about guarantees and let the organization follow from that" |
| 2 | [13:52] | Narrowed functions can be ruled out when debugging because their types do not mention photos. | "none of their type signatures have anything to do with a photo" |
| 3 | [14:38] | Narrowing shrinks the lines to inspect during a debugging session from 812 to about 270. | "we've essentially gone from 812 lines all the way down to like 270 just by virtue of having split out these smaller functions" |
| 4 | [19:15] | Comment-based splitting leaves the field count at 36. | "previously we had 36 Fields total in our system representing our application State and afterwards we still have 36 fields" |
| 5 | [26:56] | Extensible records are for restricting arguments. | "extensible records are useful to restrict arguments not for data modeling" |
| 6 | [32:17] | Recursive update calls couple branches. | "now we've actually coupled these two branches of our update right now whenever hide menu has a change in its logic" |
| 7 | [42:16] | Map functions exist to avoid a large config problem. | "the purpose of map html. map and command. map it's to avoid the specific problem of having too much config" |
| 8 | [44:33] | Update is just a function and can return anything. | "update is just a function and functions can return stuff like you can write whatever function you want" |
| 9 | [54:31] | Modeling a single source of truth removed the impossible state. | "I've made this impossible State impossible just by thinking about data modeling from the perspective of single source of truth" |
| 10 | [56:51] | The object style broadened types in every case. | "we've taken these simple apis and we've broadened their types in every single case" |

</details>
