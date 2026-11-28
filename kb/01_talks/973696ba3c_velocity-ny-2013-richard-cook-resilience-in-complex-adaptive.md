# Velocity NY 2013: Richard Cook, "Resilience In Complex Adaptive Systems"
**Speaker:** Richard Cook | **Duration:** 19:10 | **URL:** https://www.youtube.com/watch?v=PGLYEDpNu60 | **Captions:** auto-en | **Visual Dependency:** low | **Schema:** A | **System Regime:** Complex

> **Core Thesis:** Economic and workload pressure constantly push a system's operating point toward the accident boundary, and a margin that never fails gets eroded, so systems stay safe only because operators monitor, react, anticipate and learn, not because of rules or campaigns.

> **Extractor Note:** The regime label Complex is my choice. The speaker never uses the Cynefin framework. He says the systems are "complicated and more than that they're complex" [03:08], which is the basis for the label.

> **Extractor Note:** Several names are doubtful auto-captions. They are quoted as heard: "Larry heror", "rasmason", "3 m Island", "Diane vaugh", "normalization of deviants" and "www.ct.org". The talk does not let me confirm the correct spellings.

## Visual Map (Parts -> Connections -> Pattern)
```mermaid
flowchart TD
    A["Economic pressure and workload pressure"] -->|"push point away from their boundaries"| B["Operating point drifts toward accident boundary"]
    B -->|"nearing the margin triggers"| C["Counter gradient such as rules or an accident"]
    C -->|"pushes point back for a while"| D["Memory fades and crossings go unpunished"]
    D -->|"margin judged too conservative"| E["Marginal boundary moves toward accident boundary"]
    E -->|"Brownian motion more likely to cross"| B
    F["Operators monitor react anticipate learn"] -->|"hold point away from accident boundary"| B
```

| Conventional Assumption | First-Principles Reality | Concrete Story / Proof Anchor |
| :--- | :--- | :--- |
| Systems are safe because we write rules and run safety campaigns. | Campaigns have almost no effect on the operating point. Safety comes from resilience, which is monitoring, reacting, anticipating and learning by operators. | The speaker says meetings about how important safety is leave you failed, and that people who tell you to work harder have no valuable solutions. [10:56] |
| An accident teaches the organization a permanent lesson. | An accident is a huge push on the operating point, but the economic pressure keeps pushing and the memory fades. | After a healthcare.gov style outage, management says get it up whatever it costs, then it becomes "that was last year". [09:22] |
| A margin of safety that has been crossed many times without harm is too conservative. | Crossing the margin without harm moves the margin, not the accident boundary. The accident boundary stays where it was. | The three-year-old who edges up to the kitchen door line until standing next to the cook. [14:01] |
| We should study why systems fail. | The interesting question is why systems work so well when experience says they should not. | The speaker contrasts old models about why accidents happen with new models about why they do not, and calls it safety 1 versus safety 2. [16:23] |

## Core Mechanics & Invariants
- **Law of systems development:** Every system always operates at its capacity. When an improvement or new technology arrives, people stretch it. Systems are so expensive, effortful and important that they always run at the edge of failure. [00:47]
- **Three boundaries:** The economic boundary of failure: outside it you go out of business. The unacceptable workload boundary: crossing it means people drop from exhaustion. The acceptable performance boundary: your own definition, such as mean time between failure, no outages or nobody dies. A working system is always inside the space they enclose. [06:16]
- **Operating point:** At every moment the system sits at one point in this space. The point must move, in an almost Brownian way, because it has to adjust to different situations. An accident or failure of performance is the point going outside the system boundary. [07:01]
- **Pressure gradients:** Management pressure pushes the point away from the economic failure boundary. The closer the point gets, the higher the gradient and the larger the force. The same holds for the workload boundary. [07:47]
- **Drift as a vector sum:** These vectors add together, and the operating point gradually moves toward the accident boundary. [08:35]
- **Counter gradients:** The way to avoid accidents is to apply a counter gradient: notice you are near the accident level and push back. New rules push the point back a little, then it drifts out again. [08:35]
- **Accidents as counter gradients:** An accident moves the point a lot. After one, the instruction becomes get it up at any cost, which pushes the point hard against the economic failure boundary. The effect is not permanent because economic pressure continues all the time. [09:22]
- **Marginal boundary:** An imaginary line inside the accident boundary, held up by rules and agreements such as speed limits and rules of the road. When the point gets close to it, that is a signal that the point needs attention. [11:41]
- **Asymmetric knowledge:** We know a lot about the marginal boundary and very little about where the accident boundary is, because we have few accidents. The only information about the accident boundary is crossing it. [12:27]
- **Normalization step by step:** Ordinary operations take the point past the margin. Operators come back each time. Over many crossings people ask why they are concerned, and they move the margin. The speaker names this the normalization of deviants (as heard), coined by Diane vaugh (as heard) writing about the Challenger launch decision. [14:48]
- **Invariant of the drift:** The marginal boundary shifts toward the accident boundary, but the accident boundary stays where it was because the technology and nature of the system did not change. [14:48]
- **Where safety lives:** In the short run, resilience is entirely concentrated in the operator community. Operators continuously monitor, exploit opportunities, estimate the distance to failure, react to threats, anticipate and learn. The speaker says these are not discrete activities, only words for one complex activity. [04:42]

## Failure Modes, Incentives & Boundary Conditions
- **Efficiency pressure never relaxes:** The accountants believe you are about to go out of business, so the force on the point grows as it nears the economic boundary. Any safety gain is spent back on efficiency. [07:47]
- **Forgetting as delayed feedback:** An outage becomes a couple of weeks, then a couple of months, then "that was last year". The strong push from an accident fades while the economic push stays. [10:09]
- **Exhortation fails:** Safety campaigns and team meetings about uptime have almost no effect on the operating point, yet people hold them because they do not know what else to do. [10:09]
- **Successful crossings teach the wrong lesson:** Repeated experience with successful operation makes the margin look too conservative. Nothing bad happened, so the margin is changed. The speaker calls this flirting with the margin. [14:48]
- **Brownian motion makes the closer margin dangerous:** Once the margin has crept out, the random movement of the point makes it much easier to land in a situation that creates the accident. [15:33]
- **Blind spot on the accident boundary:** Because we have few accidents, we learn where the boundary is only by crossing it. All the attention goes to the margin, which is the part we can see. [12:27]
- **Adaptation is hard to characterize:** The systems change in planned and unplanned ways, with reactive and responsive adaptation, on time scales from seconds to years or decades, all at once. [03:55]
- **Future safety criticality:** The speaker says web app systems become business critical, and business critical systems become safety critical, so the stakes of the drift rise. [02:21]
- **Limit of what the talk shows:** The speaker says the underlying research covers operating rooms, emergency rooms, intensive care units, airline and military cockpits and semiconductor wafer fabs, but he does not present that research here. Evidence for the claims in software operations is Not established by this source. [01:34]

## See the Matrix (3 Questions to Ask in the Wild)
1. When did someone last change a limit, alert threshold or review rule because "we crossed it a hundred times and nothing happened", and did anything about the system itself change at the same time?
2. Which push is stronger on your team, the pressure to cut cost and workload or the memory of the last big outage, and how many months old is that outage?
3. If the operators who watch the system were removed tomorrow, what would still stop the operating point from drifting, other than rules and safety meetings?

<details>
<summary><strong>Timestamped Evidence Ledger (Click to expand)</strong></summary>

| # | Time | Claim | Verbatim Transcript Snippet |
| :--- | :--- | :--- | :--- |
| 1 | [00:47] | Every system is stretched to its full capacity whenever it improves. | "every system always operates at its capacity as soon as there's some improvement some new technology we stretch it" |
| 2 | [03:55] | Adaptation happens in many cycles at once, which makes systems hard to describe. | "multiple adaptation Cycles going on simultaneously across these large systems which are very very hard to characterize" |
| 3 | [07:01] | An accident is the operating point leaving the system boundary. | "a failure of performance is when that operating Point goes outside of that system boundary" |
| 4 | [07:47] | Management pushes the point away from the economic failure boundary. | "there is always a management pressure for economic efficiency to push the operating point of the system away from the economic failure boundary" |
| 5 | [09:22] | Even an accident does not permanently change the economic push. | "even accidents fail to have a permanent effect on that boundary the economic pressure continues to push that all the time" |
| 6 | [10:09] | Safety campaigns do almost nothing to the operating point. | "these have almost no effect whatsoever on the operating point and so as you can see there's not much value to them" |
| 7 | [12:27] | The accident boundary is poorly known because accidents are rare. | "we actually know very little about where the accident boundary is because we don't have a lot of accidents" |
| 8 | [14:48] | The margin is moved closer to the accident boundary over time. | "over time we move the marginal boundary closer to the accident boundary" |
| 9 | [16:23] | The safety model shifts from why accidents happen to why they do not. | "our old system models were about why accidents happen our new system models are about why they don't" |
| 10 | [17:09] | Safety does not come from rules, recent accidents or campaigns. | "the reason that we don't have the accidents is not because of new rules or or the recent accidents we've had or safety campaigns" |

</details>
