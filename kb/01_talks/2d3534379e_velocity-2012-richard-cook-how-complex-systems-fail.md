# Velocity 2012: Richard Cook, "How Complex Systems Fail"
**Speaker:** Richard Cook | **Duration:** 28:21 | **URL:** https://www.youtube.com/watch?v=2S0k12uZR14 | **Captions:** auto-en | **Visual Dependency:** low | **Schema:** A | **System Regime:** Complex

> **Core Thesis:** Systems stay up because operators continuously monitor, respond, adapt and learn in the messy system as found, not because the system as imagined was designed reliable, so designers must expose controls, internals and maintenance to operators to engineer that resilience ahead of time.

## Visual Map (Parts -> Connections -> Pattern)
```mermaid
flowchart TD
    A["System as imagined with static state diagrams"] -->|"hides controls and internals"| B["System as found with stochastic behavior"]
    B -->|"produces surprises and novel conditions"| C["Operators monitor respond adapt learn"]
    C -->|"creates resilience at operations time"| D["Few accidents despite hazards"]
    D -->|"success goes unexamined"| A
    E["Reliability from layers and defense in depth"] -->|"built at design time"| A
    F["Expose controls and lift points and open objects"] -->|"supports operators"| C
```

| Conventional Assumption | First-Principles Reality | Concrete Story / Proof Anchor |
| :--- | :--- | :--- |
| The surprising thing about complex systems is that they fail so often. | The surprise is that accidents are so few. Given how systems are designed, run and maintained, there should be crashes all the time. | The cube tap on the outlet in the corner, the only thing still powered after all the other power to the server had been kicked out. [03:17] |
| A system is what its state diagrams, rack layouts and fault trees say it is. | Those are the system as imagined: static and deterministic. The system as found is dynamic, stochastic, and always under maintenance. | The meantime between maintenance is zero, so you are always doing something. [15:40] |
| A reasonable feature plus reasonable setup gives a safe system. | Reasonable parts can combine into a hidden time bomb that only fires after a long delay. | The infusion pump hospital: pumps stopped accepting commands one year after install, about 20 percent of pumps down by 45 minutes past the hour. [07:09] |
| Reliability built at design time (layers, redundancy, formal review) is what we want. | What we want is resilience: withstanding transients, recovering fast, and handling situations never considered at design time. | The list of reliability ingredients versus the list of resilience needs, set side by side. [20:21] |
| Protect the system from people by hiding controls and abstracting details. | At 3:00 in the morning only operators can help, so controls, lift points and internals must be exposed and operators trusted. | Heavy machinery carries markers that show where to lift it, because it is going to get moved. [24:12] |

## Core Mechanics & Invariants
- **Inverted question:** The title promises how complex systems fail, but the speaker instead addresses how they do not fail, because people look at failure often and at success rarely in an operational setting. Nobody calls at 3:00 in the morning to say the system is running well. [00:53]
- **Evidence base:** The claims rest on 25 years of research in surgical operating rooms, emergency rooms, intensive care units, commercial and military cockpits, some military software systems, semiconductor wafer fabs, and electrical power distribution and generation. [04:02]
- **Infusion pump mechanism, step by step:** (1) A hospital consolidates to one vendor and replaces every infusion pump on the same day. (2) A mandatory software upgrade time is set in each pump, and nobody thinks about it, so it is set one year ahead. (3) After that time passes, the pump accepts no new commands until it gets new software. (4) About a year later, 20 minutes after midnight, the first call comes in, then the second, third, fourth and fifth in rapid succession. (5) By 45 minutes after the hour about 20 percent of the pumps are out. [06:22]
- **Why the incident was contained:** One biomedical technician swapped pumps, found the cause, and tweaked the value on every pump over the next 24 hours. The trigger was the one-year anniversary of service, not January 1st. [08:41]
- **The counterfactual with no technician:** Running pumps would keep working at the moment of rollover. Only when someone tried to change something would a pump stop. With six or 700 devices, none would be running about 7 or 8 hours later. [09:29]
- **Shape of the real world:** Surprises are existential threats to the core mission, not small latency wobbles. Demand and optempo vary a lot, stuff does not work as advertised, novel conditions are common, systems need tailoring, users bring unanticipated variety, technology and people change constantly, and there is both shallow and deep conflict. [11:47]
- **Two views compared:** Systems as imagined are static and deterministic, met in design, development, and in reviews after failure, with state transition diagrams and fault tree analysis as archetypes. Systems as found are dynamic and stochastic, met in implementation, operations, maintenance and recovery from transients. [16:26]
- **Maintenance invariant:** The meantime between maintenance is zero. [15:40]
- **Four components of operations:** Monitoring, responding (to understand and anticipate, not merely react), adapting, and learning. The speaker defines resilience as the combination of these four activities. [18:00]
- **Reliability versus resilience:** Reliability is made at design time from stiff boundaries, many layers, formalisms, defense in depth, redundancies, interference protection, abstractions that hide details, assurance mechanisms, formal reviews and accountability functions. Resilience is the ability to withstand transients, recover smoothly and swiftly, prioritize high-level goals and choose which to sacrifice, respond to situations never considered at design time, and adapt to change. [20:21]
- **The design agenda for an as engineered world:** Support continuous maintenance, reveal the actual controls to operators, show the lift points, support mental simulation by presenting deep knowledge of system status, and open the objects and methods. [22:38]
- **Operator-facing agenda:** Convince designers that operations are competent to hold the keys, make resilience engineering the first priority for next-generation systems, and commit resources to discovering, understanding and supporting resilience across the component life cycle. [27:18]

> **Extractor Note:** The captions render the maintenance term as "mtbb" and "Mt MTB uh M". From context the speaker means mean time between maintenance, and the card uses that reading.

> **Extractor Note:** The captions render a method name as "Fram" and the people as "Eric Hogle" and "Hol Nagle". These look like FRAM (functional resonance analysis method) and a researcher named Hollnagel, but the transcript only gives the phonetic forms, so treat the spellings as unverified.

## Failure Modes, Incentives & Boundary Conditions
- **Delayed trigger from a configuration choice:** The pump upgrade setting was reasonable when set and invisible for a year. The failure arrives only when a time threshold passes, so any test or review done in the first year sees nothing wrong. [08:41]
- **Failure grows only if operators are absent:** The same fault is a 20-minute hiccup with a technician on site and a total outage after 7 or 8 hours without one. The boundary condition is human presence and the ability to touch the controls. [09:29]
- **Untested features:** Many features are not tried for many years after installation, and then they turn out not to work as expected. [11:00]
- **Review after failure uses the wrong model:** Every review or evaluation after a failure is done in the system as imagined, with fault trees and probabilistic risk assessments, so it explains little about what operators actually did. [16:26]
- **Hidden operator community:** The learning that sustains resilience happens in groups of shift workers, often paid by the hour and anonymous in corporate hierarchies, with whom most designers have no contact. Designers who never meet them cannot design for them. [18:46]
- **Design incentive to lock people out:** Many designers try to make it impossible for people to do things, which the speaker calls subversive to reverse. But resilience needs people to act where they are the only ones who can. [23:26]
- **Abstraction as a boundary:** Hiding detail in layers of abstraction and black box devices has run its course, because reasoning about a running system requires knowing what is inside. The speaker's example is setting up a PC wireless card, where the hard part is seeing inside the layers. [25:44]
- **Open question the speaker does not resolve:** Are the successes we see because of the designs or in spite of them? The speaker does not claim an answer in this passage and asks whether resilience can be engineered ahead of time as the 64 million dollar question. [14:07]
- **Caveat on evidence:** The speaker says this is not their usual audience and that they do not know what the findings mean for IT design and operations, only what they should mean. [03:17]

## See the Matrix (3 Questions to Ask in the Wild)
1. Which features or settings in our system carry a hidden time threshold, such as an expiry or mandatory upgrade date, that nobody has exercised since installation?
2. If the on-call operators were absent for 8 hours, which running components would degrade the first time someone needed to change something?
3. Does our incident review use only the system as imagined, such as diagrams and fault trees, or does it reconstruct what operators actually monitored, adapted and learned?

<details>
<summary><strong>Timestamped Evidence Ledger (Click to expand)</strong></summary>

| # | Time | Claim | Verbatim Transcript Snippet |
| :--- | :--- | :--- | :--- |
| 1 | [00:53] | The talk is about how systems do not fail, since success is rarely examined. | "I'm going to talk about how complex systems don't fail and and the reason is because it's something" |
| 2 | [02:30] | The surprise is how few accidents occur. | "is not that there are so many accidents it's that there are so few" |
| 3 | [07:55] | A pump past its upgrade time refuses commands until it has new software. | "it will no longer accept new commands until it gets new software" |
| 4 | [08:41] | The pump held a latent failure that fired on its one-year anniversary. | "there's a time bomb ticking in it that's going just waiting for the click over of the one-year anniversary" |
| 5 | [11:00] | Installed features often go untried for years and then fail to work as advertised. | "stuff don't work as advertised which is a real problem because there's lots of stuff that we have in our systems" |
| 6 | [15:40] | Maintenance never stops, so the interval between maintenance is essentially zero. | "we're always doing some sort of Maintenance the maintenance intervals is essentially zero" |
| 7 | [18:46] | Resilience is made of four activities. | "we're talking about monitoring and responding and adapting and learning and we we're actually putting those all together" |
| 8 | [19:33] | Designers aim at reliability. | "we design them for reliability that's the code word that you encounter most of the time" |
| 9 | [23:26] | Operators must be trusted with controls. | "we must trust them with the controls to our systems" |
| 10 | [24:12] | Systems should mark where they can be picked up and moved. | "we have to start building systems that show the lift points in the system itself" |

</details>
