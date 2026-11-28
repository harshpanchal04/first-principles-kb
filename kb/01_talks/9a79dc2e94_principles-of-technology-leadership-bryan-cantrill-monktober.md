# Principles of Technology Leadership | Bryan Cantrill | Monktoberfest 2017
**Speaker:** Bryan Cantrill | **Duration:** 51:22 | **URL:** https://www.youtube.com/watch?v=9QMGAtxUlAc | **Captions:** auto-en | **Visual Dependency:** low | **Schema:** A | **System Regime:** Complex

> **Core Thesis:** Principles are universal truths that must be spelled out even though humans fail them. Organizations that replace them with clever slogans, or treat integrity, decency and the law as obstacles, produce harm. Leaders must live the stated values and treat the law as a constraint.

## Visual Map (Parts -> Connections -> Pattern)
```mermaid
flowchart TD
    A["Principles are universal truths such as integrity honesty decency"] -->|"must be spelled out"| B["Aspirations become visible and people can be held to them"]
    B -->|"leader must live them"| C["Values shape what people actually do"]
    D["Slogans and contradictory lists such as Amazon and Uber"] -->|"replace principles"| E["No guidance for judgment"]
    E -->|"inherited by a new generation"| F["Uber behavior such as Greyball and red lights"]
    F -->|"report says values were the problem"| G["Values must be fixed"]
    G -->|"treat integrity decency and law as constraints"| A
```

| Conventional Assumption | First-Principles Reality | Concrete Story / Proof Anchor |
| :--- | :--- | :--- |
| Principles and values are the same thing, so one word covers both. | A principle is a truth that does not vary with culture. A value is a relative priority, and two people can rank two good things differently and both be fine. | The frugal person versus the person who believes quality needs spending: both are fine values, neither is a principle [02:20] |
| Stating principles is pointless because we are hypocrites and will not live up to them. | Hypocrisy is part of the human condition. Without a stated aspiration nobody can live up to it, and the statement becomes the tool for correcting the failure. | The Declaration of Independence written by a slave holder, then used in the 1863 Gettysburg Address and by Martin Luther King to attack that hypocrisy [08:35] |
| A list of leadership principles with catchy verbs makes a strong culture. | A list of fourteen items that mix values, assertions and contradictions gives no usable guidance. Real principles are integrity, honesty and decency. | Amazon's 14 leadership principles, including "are right a lot" and the pair of tenacious conviction and disagree and commit [28:05] |
| A new disruptive company can write its own codes from scratch because it is not burdened by the past. | A company with no inherited wisdom or humility needs an adult to review its principles. Its own code can justify harm. | Uber's 14 cultural values, including meritocracy and toe stepping, always be hustling and let builders build, which an investigation found were used to justify poor behavior [48:04] |
| What works for software, ripping out what is broken and rewriting it, works for society. | Society is not software. The law and societal constraints still apply when software runs through the world. | The speaker says what is right for software is not necessarily right for society, and that companies must treat integrity, decency and the law as constraints [50:22] |

> **Extractor Note:** The captions garble several names. "Levin Dow ski", "levin dosti" and "Anthony live in Dao ski" appear to be variant renderings of one person's name. "Susan power" and "Suzanne Powers" appear before the caption "Susan Fowler". "Scott's" at the end is quoted as heard and may be a caption error. "Eckstrom" at [06:09] is quoted as heard.

## Core Mechanics & Invariants
- **Definition of a principle:** a fundamental universal human truth, something we do not disagree on, which does not vary with culture or time. Integrity, honesty and decency are the speaker's examples [01:35]
- **Definition of a value:** an expression of relative priority, where both things compared can be good attributes. The frugal versus spend-for-quality example shows a disagreement that is acceptable [02:20]
- **Why spell out what everyone agrees on:** humans do not always live up to their aspirations, so the aspirations must be made clear first, or nobody can live up to them [04:36]
- **Purpose as the driver:** the speaker cites the three factors in Daniel Pink's triad, autonomy, mastery and purpose, from the book Drive. The speaker says a leader's job is to supply them [13:14]
- **The values-based management example:** Robert Haas ran Levi Strauss and Company in the late 80s and into the 90s. In the 1990 Harvard Business Review interview his first answer on managing for values was to examine his own behavior and management style against the values the company professed [15:36]
- **Leaders are the transmission channel:** people will do what the leader does as much as what the leader says, so a leader must live the articulated values. The speaker compares it to children noticing a parent's hypocrisy at once [16:22]
- **Honesty as the answer to contradiction:** when the same company closed plants while championing empowerment, the stated answer was that the most basic value is honesty, so the company must be honest and transparent about hard decisions [17:10]
- **The Sun mantra:** "kick butt and have fun" meant a fair fight, with competition done in an open and honest way. The fuller version in the farewell email ended with Sun not cheating, lying or breaking the rule of decency [17:58]
- **The measure the speaker admires:** the farewell email says its author never had to hide the newspaper in shame from his children. The speaker reads this as holding your chin high with your children whether you succeeded or failed [21:51]
- **Success is not opposed to principle:** Sun generated 200 billion dollars in revenue and the speaker calls the idea that you must choose between financial success and integrity a false dichotomy [22:38]
- **The action test:** the speaker wants principles that give guidance for any action. Amazon's items fail it as a list, since several are values or contradictory assertions, not principles [33:28]
- **The constraint rule:** companies must treat integrity, decency and the law as constraints on the problem they are solving. If the law should change, change it democratically [50:22]

## Failure Modes, Incentives & Boundary Conditions
- **Slogans become literal:** "don't be evil" started as a joke, but the speaker says it is read ever more literally, as a bar of not being actually evil while doing shady things [23:26]
- **Motto versus behavior:** Facebook's "move fast and break things" was changed to move fast on stable infra, but the speaker says the things now breaking look a lot more like democracy [24:12]
- **Assertions in place of principles:** "are right a lot" is, in the speaker's words, a naked assertion that rules by fiat. It leaves unclear whether a leader who is wrong stops being a leader [28:05]
- **Contradictory instructions:** the speaker points out that conviction without compromise, disagree and commit, and being right a lot cannot all hold together. The result is a mishmash of contradiction [32:42]
- **Danger lies in what principles inspire:** the speaker says the problem is not Amazon's list in itself but what it inspires in the next generation [33:28]
- **No inherited wisdom:** the Mickens "me want services" companies are new by definition. The speaker says they lack inherited wisdom or humility and treat that as a strength, so their own principles are likely to be a disaster [35:48]
- **Unclear terms hide behavior:** toe stepping was explained by a former Uber chief executive as meaning listening, and the speaker says to use the word listening instead [38:06]
- **Greyball as an engineering failure:** software was written so regulators saw a different view of the service in cities that had not approved it. The speaker says a software engineer implemented it and bears some responsibility [41:09]
- **Ignoring the permit letter:** a California DMV letter said the self-driving cars lacked the required permits. The speaker concludes the company simply thought it was above the law [42:41]
- **Personal stake in the red light:** the speaker describes a car running a red light at a crosswalk by a preschool where their children went, which grounds why the laws exist [44:14]
- **Delayed correction:** a retaliation story came out through a blog post, and the speaker says only investors leaving and customers walking away forced change. The report then named the cultural values as a problem [47:17]
- **Software values leak into organizations:** rip it out and rewrite it works in software but not in society. The speaker also names cryptocurrency and strong AI as cases of greater burden on software people [48:50]
- **Boundary of the ask:** the speaker accepts that changing society makes it hard to change the law, and asks only that the law be changed democratically if it should change [50:22]

## See the Matrix (3 Questions to Ask in the Wild)
1. Does this organization list values or principles that contradict each other, so that a person cannot follow all of them at once in a real decision?
2. When leaders in this team face a hard decision, do their own visible behaviors match the values they wrote on the wall, and would a new hire notice a gap within a week?
3. Is there code or a process here that shows one view of the system to an outsider such as a regulator or auditor and a different view to insiders, and does anyone treat the law as an obstacle instead of a constraint?

<details>
<summary><strong>Timestamped Evidence Ledger (Click to expand)</strong></summary>

| # | Time | Claim | Verbatim Transcript Snippet |
| :--- | :--- | :--- | :--- |
| 1 | [02:20] | Values are relative priorities, not universal truths. | "values are expressions of relative priority things that are important to me relative to other things" |
| 2 | [04:36] | Without a stated aspiration, nobody can live up to it. | "but if we don't make clear what those aspirations are we can't possibly hope to ever live up to them" |
| 3 | [15:36] | A leader must live the values the leader articulates. | "this is really important this is saying that like if when you articulate values you as a leader or any leader needs to live those values" |
| 4 | [21:04] | The Sun farewell email stressed not cheating while breaking conventional business practice. | "that son did not cheat lie or break the rule decency a lot of decency while we enjoyed breaking the rules of conventional wisdom" |
| 5 | [28:05] | The speaker rejects "right a lot" as a principle. | "that's just like a naked assertion that's just like ruling by Fiat" |
| 6 | [41:09] | Greyball gave regulators a different view of the service. | "that that uber wrote to give regulators a different view of uber so in cities that had not yet approved uber" |
| 7 | [44:14] | The speaker rejects hustling as a reason to endanger a child at a crosswalk. | "your desire to always be hustling is not worth my kid under the wheels of your broken car" |
| 8 | [47:17] | The investigation found the cultural values to be a problem. | "the cultural values actually are a problem the 14 cultural values need to go" |
| 9 | [48:50] | What is right for software is not automatically right for society. | "what is right for software is not necessarily right for society" |
| 10 | [50:22] | Companies must treat integrity, decency and the law as constraints. | "companies must must treat integrity decency and the law as constraints on the problem they're solving" |

</details>
