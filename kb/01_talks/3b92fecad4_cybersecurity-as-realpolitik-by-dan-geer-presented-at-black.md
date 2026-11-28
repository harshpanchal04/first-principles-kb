# Cybersecurity as Realpolitik by Dan Geer presented at Black Hat USA 2014
**Speaker:** Dan Geer | **Duration:** 54:35 | **URL:** https://www.youtube.com/watch?v=nT-TGvYOBpI | **Captions:** auto-en | **Visual Dependency:** low | **Schema:** A | **System Regime:** Complex

> **Core Thesis:** Cyberspace power now outgrows institutions' ability to steer it, so policy must bound dependence, make fallbacks and liability real, and choose the least worse option, because the root cause of risk is dependence on expectations of system state.

## Visual Map (Parts -> Connections -> Pattern)
```mermaid
flowchart TD
    A["Everything connected to everything"] -->|"creates"| B["Dependence on expected system state"]
    B -->|"produces"| C["Common mode failure and surprise"]
    C -->|"triggers"| D["Demand for state power and surveillance"]
    D -->|"pushes toward"| E["Convergence of cyberspace and meatspace"]
    E -->|"feeds back"| A
    F["Bound dependence with policy"] -->|"breaks the loop at"| B
    F --> G["Reporting and liability and fallbacks"]
    G --> H["Heterogeneity and fast recovery"]
```

| Conventional Assumption | First-Principles Reality | Concrete Story / Proof Anchor |
| :--- | :--- | :--- |
| Being taken seriously means cybersecurity gets handled well. | Being taken seriously is not the same as being taken usefully, coherently or lastingly. Policy now outruns any single person's grasp of the field. | Laws such as the Digital Millennium Copyright Act and the Computer Fraud and Abuse Act, plus executive agency actions, put the field at the forefront of policy. [04:01] |
| Defenders will learn of their own breaches. | The victim often does not discover the breach. Third parties do, so silence by finders means the victim may never know. | Verizon's data breach report and the index of cyber security: 70 to 80 percent of breaches are found by unrelated third parties. [18:44] |
| Software liability would be impossible or would end computing. | Product liability is old and general. Only religion and software escape it, and a strawman rule can let a vendor escape liability by shipping source. | The code of Hammurabi, 1750 BC, put a negligent builder to death if the house fell in and killed its owner. [26:26] |
| Finding and fixing more vulnerabilities always helps. | It helps only if vulnerabilities are sparse. If they are dense, finding them is wasted money and security theater. | Schneier's sparse versus dense question in the Atlantic, and the idea to pay 10x for every vulnerability and make each one public. [37:24] |
| A bigger and more connected system is a more capable one. | Each added dependency adds surprise. The financial industry itself admitted it cannot manage its dependencies. | The financial industry asked for a war council with eight federal agencies, reported in Bloomberg that week. [50:28] |

## Core Mechanics & Invariants
- **Dependence is the risk:** One is in a state of security if and only if there is an absence of unmitigated surprise. The more is put on the internet, the broader the surprises become. So the root cause of risk is dependence, and most of all dependence on expectations of system state. [50:28]
- **Bound dependence or get common mode failure:** The financial firm has no way to mitigate common-mode failure. The speaker states that if dependence is not bounded, common mode failure is invited. The most insidious sources are designed faults that make redundant copies of the same software fail under identical conditions. [51:13]
- **Mandatory reporting, two tiers:** The CDC model has three capabilities: mandatory reporting of communicable diseases, data analytic skill to tell a statistical anomaly from an outbreak, and teams that take charge of an event such as Ebola in Miami. The speaker recommends the CDC model for cyber events above a severity threshold that is yet to be negotiated. [17:12]
- **Voluntary near-miss channel below the threshold:** The aviation safety information analysis and sharing system was set up in 2007 by a government contractor. It takes near-miss data and returns anonymized benchmarking and improvement reports. Today 44 airlines take part voluntarily. The speaker pairs this voluntary channel with the mandatory CDC model above the threshold. [21:00]
- **ISP choice with an exclusive trade:** An ISP may charge based on content, but then it is responsible for that content. Or it may take common carrier protection, inspect nothing, act on nothing and charge only for carriage. The ISP gets one of the two, not both. [24:08]
- **Software liability in three clauses:** Clause 0 moves intentional damage to the criminal code. Clause 1 limits liability to a refund if the vendor ships complete buildable source with a license that allows disabling any functionality or code, and the speaker adds a bill of materials. Clause 2 is normal product liability for everything else. [27:23]
- **What Clause 1 asks and what it leaves alone:** The word disabling is chosen with care. Users need only be able to disable parts they do not trust, not to modify how the program works. Liability is limited even if the licensee never reads the source, as long as the licensee received it. Other copyrights stay with the maker. [28:10]
- **Sunrise period:** Most commercial software would fall under Clause 2, so software houses need a reasonable chance to clean up or move to Clause 1. The suggested sunrise period is five years and no more. [30:28]
- **Embedded systems rule:** Embedded systems need either a remote management interface or a finite lifetime. They cannot be immortal and unfixable. [35:06]
- **Algorithmic agility:** The security benefit of swapping algorithms is what you can turn off, not what you can turn on. The second algorithm must already be in place, with a way to choose among them. An alternative is to always use both, encrypting with one and super encrypting with another so that either failing does not matter. [34:19]
- **Bug market corner:** Announce that the government pays 10x any competing bid. When bids are high, a finder knows someone else will find the same flaw, so he sells at once. If the vulnerabilities are made public, the inventory of cyber weapons held by others is zeroed where it stands. [38:11]
- **Abandonment rule:** If company X abandons a code base, that code base must become open source. Either you support it or you give it to the public, like registering a car or losing it to someone else. [45:54]
- **Convergence loop:** If cyberspace becomes like meatspace, borders and jurisdictions return. If meatspace becomes like cyberspace, a single technical government follows. The speaker says resiliency and freedom come only from heterogeneity. [47:25]

> **Extractor Note:** The captions garble several names. "Chris anguish" at [07:52], "Kim Thompson" at [25:39], "net witness" at [14:04], "our networks" at [14:51] and "AIAS" and "ASI as4" at [21:00] and [21:47] are quoted as heard. The talk gives no spelling for them.

> **Extractor Note:** The captions render Clause 0 and Clause 1 with some noise ("student intent", "Paul hiding camp"). The three-clause structure above is read from the surrounding sentences, not from a clean caption of each phrase.

## Failure Modes, Incentives & Boundary Conditions
- **Cheap surveillance escapes budgets:** Government controls its subunits by how much money it can hand out. If surveillance becomes too cheap to meter, it needs no appropriation and sits outside checks and balances. The speaker says this shifts power to the executive and away from the legislature. [11:43]
- **Mandatory reporting is not easy:** Diseases are treated by professionals and malware by amateurs. Diseases spread within jurisdictions before going global, while malware is global from the start. Diseases have predictable behaviors, and cyber threats come from sentient opponents. [21:47]
- **Near-miss reporting meets resistance:** Airlines do not welcome more regulation. They fear the reputational and legal consequences of exposing near accidents, which are also more ambiguous than accidents. [21:00]
- **Liability brings nasty surprises:** The speaker expects the short run to bring surprises as badly built source code becomes visible. Open source communities must keep their build environments and source available indefinitely. Software houses will protest loudly. [31:14]
- **Strike back is dismissed:** Attribution is hard, shared infrastructure is a problem, and only large entities can strike back effectively. The Microsoft and FBI action against the GAMEOVER Zeus Trojan is the example, and the speaker calls it expensive therapy in limited supply. Smaller entities can only invest in fast recovery. [32:47]
- **Vulnerability hunting as a job has a side effect:** When it stopped being a hobby paid in bragging rights, finders stopped sharing. The speaker notes that the percentage of attacks involving a zero-day has risen. [37:24]
- **The bug-corner plan depends on sparse bugs:** If vulnerabilities are uncountably dense, the cornering does not help and the problem gets worse, because vendors spend all their time fixing. [38:56]
- **Machine-written code may break the sparse assumption:** Colleagues see web applications of two gigabytes with 20,000 variables, written by a machine, and still find vulnerabilities in them. The speaker says he does not know how this changes the analysis. [39:42]
- **Auto-update cuts both ways:** If phone auto-update becomes a condition of merchantability and the phone holds the keying material that says its user is you, a court order could demand a special auto update for evidence. [45:54]
- **Complexity beyond operation:** The 2008 financial crisis proved that systems can be built more complex than they can be operated. Stress tests were the best counter there, and the speaker says the cyber field needs them even more. [52:00]
- **Wisdom has no supply:** Sadder but wiser security people come only from experienced tragedies, and no one has experienced a world where everything is connected to everything. Until such people exist, the speaker reduces his own dependence on the digital world. [53:33]

> **Extractor Note:** The speaker says the right to be forgotten is "appropriate and advantageous" and "does not go far enough" at [42:50]. The captions are noisy there, so the exact wording of the privacy definition (the effective capacity to misrepresent yourself) is the only part treated as firm here.

## See the Matrix (3 Questions to Ask in the Wild)
1. If one shared component, vendor or service failed tomorrow, how many of our systems would fail under identical conditions, and can we show we can run without it?
2. Who finds our failures first, our own monitoring or an unrelated third party, and what rule forces anyone to tell us or the wider community?
3. For every device, library or code base we run, can we disable the part we do not trust, can we fix it remotely, and what happens when its supplier abandons it?

<details>
<summary><strong>Timestamped Evidence Ledger (Click to expand)</strong></summary>

| # | Time | Claim | Verbatim Transcript Snippet |
| :--- | :--- | :--- | :--- |
| 1 | [08:38] | The NSA deputy director scored cybersecurity as all offense, with a football style score. | "we'd be 20 minutes into the game and the score would be 462 to 456 that is to say all offense" |
| 2 | [18:44] | Most breaches are found by outsiders, not by the victim. | "seventy to eighty percent of data breaches are discovered by unrelated third parties not by the victim" |
| 3 | [26:26] | Liability for bad building work is very old, shown by Hammurabi. | "the code of hammurabi from BC 1750 if a builder builds a house for someone and does not construct it proper" |
| 4 | [28:10] | Clause 1 limits liability to a refund if source can be inspected and disabled. | "the licensee decides their liability is limited to a refund clause 1 is how to avoid liability" |
| 5 | [30:28] | Software houses get a fixed grace period before Clause 2 applies. | "so a sunrise period is required we suggest five years and no more" |
| 6 | [35:06] | Embedded systems need a remote interface or a finite life. | "embedded systems either have to have a remote management interface or they have to have a finite lifetime" |
| 7 | [38:11] | The government should offer ten times any competing bid for vulnerabilities. | "we simply announced will pay 10x show us a competing bid and we'll pay your 10x" |
| 8 | [50:28] | Dependence, above all on expected system state, is the root of risk. | "the root cause of dependence is the root cause of risk is dependence and most especially dependence on expectations of system state" |
| 9 | [51:13] | Not bounding dependence invites common mode failure. | "bounding dependence is the only way out if we don't bound dependence we invite common mode failure" |
| 10 | [52:00] | The 2008 crisis showed systems can exceed operators' ability. | "the 2008 financial crisis proved that we can build systems more complex than we can operate" |

</details>
