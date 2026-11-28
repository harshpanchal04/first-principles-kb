# Jim Keller: Moore’s Law is Not Dead
**Speaker:** Jim Keller (introduced by Tsu-Jae King Liu, hosted by Eric Paulos) | **Duration:** 1:04:53 | **URL:** https://www.youtube.com/watch?v=oIG9ztQw2Gc | **Captions:** manual-en | **Visual Dependency:** low | **Schema:** A | **System Regime:** Complex

> **Core Thesis:** Moore's Law is a cascade of many different diminishing-return curves, so each visible limit gets replaced by a new kind of innovation, and the real constraint is whether teams believe the scaling will continue and prepare for it [13:14].

## Visual Map (Parts -> Connections -> Pattern)
```mermaid
flowchart TD
    A["One technology on a diminishing return curve"] -->|"limit becomes visible"| B["Experts declare the end"]
    B -->|"mindset sets direction"| C["Teams prepare or do not prepare"]
    C -->|"preparing teams find new hows"| D["Next curve of a different kind"]
    D -->|"cascade of curves"| E["Accelerating return of total computing"]
    E -->|"faster computers give tools and ideas"| A
    E -->|"more transistors but latency and unpredictability remain"| F["Architecture and abstraction layers must change"]
    F -->|"opens"| D
```

| Conventional Assumption | First-Principles Reality | Concrete Story / Proof Anchor |
| :--- | :--- | :--- |
| One visible limit means the whole law is ending. | An accelerating return curve is made of a cascade of diminishing return curves, and the next wave is often a very different thing. People standing on the current curve see it plateau. | Paul Packan told the Wall Street Journal the team was not sure technology could go much further. The next day the then CEO Otellini said he had talked to Gordon that morning and then asked who Paul Packan was. Packan was driving the 7-nanometer transistor definition [14:00] |
| The wavelength of light stops printing smaller features. | The limit was worked around by correcting the pattern on the mask, which the speaker says gave something like 20 to 50x. EUV later reset the wavelength. | Computational lithography started in 1990 with printing with no correction, then minor correction, then printing the field on the mask so interference gives the wanted shape [20:57] |
| Power scaling is a hard wall. | A million x improvement in power was achieved in 20 years. | A Cray supercomputer target was a megawatt per teraflop in the late 1990s, and the speaker says the industry just crossed a watt per teraflop [17:52] |
| Wafers will become too expensive, so cost per transistor will cross over. | Fabs always promise the crossover soon, and the speaker says it has never happened because high-volume manufacturing radically improves the how. | TSMC announced the 16FF process, then the FFC version radically reduced the number of wafers and steps [24:52] |
| Modern programmers are just inefficient, so abstraction layers are waste. | Abstraction layers are how a small amount of human effort reaches a very large computation. | One line of code today can fire up a data center and find a cat photo. In assembly the speaker says it would take 1,000 people working for 1,000 years, and they would fail [29:33] |

## Core Mechanics & Invariants
- **The 2 by 2 matrix:** Two axes: Moore's Law is dead or not dead, and you believe in it or not. Alive and believed means twice as many transistors every couple of years, so designs get bigger and harder, but you are ready. Dead and believed is "a little delusional". Dead and not believed means a race to the bottom in a high-tech company where things are not changing. Alive and not believed is the speaker's real problem: design teams, methodologies and architects are not getting ready for the next wave of more transistors [03:58]
- **Uneven scaling numbers:** On the first scaling slide the speaker reads transistors per core up 1000x, frequency 1,000, cost per transistor 10 million, operating voltages 5 to 10x, and says wafer size has not changed much. Later he reads frequency 1,000x, transistors per core 1,000x, and transistors per millimeter 100,000x, with memory latency up 100x and instructions per cycle improved far less [06:17]
> **Extractor Note:** The speaker reads two different cost figures on two slides (10 million for cost per transistor, then 100,000 for transistors per millimeter). The slides are not visible in the transcript, so the card keeps both as heard and does not reconcile them.
- **Gordon Moore's original statement:** The speaker reads the quote as saying the number of components per circuit rises and that by 75 there will be as many as 65,000 components on a chip. He says Moore was off by only a factor of a million, since chips now hold billions of transistors and density is about 100 million transistors per square millimeter [10:55]
- **Curve structure:** Individual technologies sit on diminishing return curves (rotary phone, push buttons, touchpad). Kurzweil's plot is log-linear since the 1800s. Total computing power is on an accelerating return curve because faster computers give more technology ideas, tools to analyze, and compound growth [12:28]
- **Lithography workaround, step by step:** The wavelength went from 436 to 193 while feature scaling was exponential. Interference then appeared, so they tweaked the pattern, the wavelength and the material, then moved to computational lithography. Now AI and closed-loop data on what is printed and what causes defects is added [21:45]
- **Path to 100x density:** The speaker asked for 100 times more transistors per square millimeter. After about three weeks the engineers reached 50. The steps are pitch scaling of fins (the top of a fin is still over 100 atoms wide), nanowires with gate all around (another factor of two), stacking nanowires with p and n devices in one stack, wafer-to-wafer bonding, and die-to-die stacking [22:30]
- **3D intuition:** In a one-layer building the distance is x and y. When stacked it is x, y, z, which is "way shorter" [24:04]
- **Flash stacking:** Wire bonding stacked 8 chips and reached 16 in production. Flash makers then stacked cell layers vertically, now 128 layers. The speaker compares a Babbage difference engine from 1854 at about a meter with modern devices at a nanometer, a 10 to the nine shrink [25:37]
- **Why performance is sublinear in transistors:** Processor performance is limited by unpredictability: branch, data and sometimes instruction predictability. Floating point extensions can scale linearly and AI has been superlinear because of architectural innovation enabled by many more transistors [29:33]
- **Microarchitecture ladder:** Early computers were fetch, execute, write back. RISC stretched the pipeline, then superscalar, superpipeline and out-of-order. EV6 had three integer pipes, three floating point pipes, a 24-instruction window and hundreds of instructions in flight [30:20]
- **Sunny Cove and the window:** An 800-instruction window sustains three to six x86 instructions per clock, with massive data and branch predictors. The compiler generates basic blocks that average six instructions, which the hardware places in the window to find parallel dependency graphs [32:42]
- **IPC versus latency:** IPC went from 0.3 to three or four, only 10x, while memory latency went from one clock to hundreds of clocks. At 4 gigahertz and 100 nanoseconds latency is a lot of cycles [32:42]
- **Total gains:** Frequency from 5 megahertz to 4.2 gigahertz Ice Lakes, performance 14,000x, and a roadmap to 50x more transistors [34:12]
- **Feynman endpoint:** Current transistors are 1,000 by 1,000 by 1,000. Getting to 10 by 10 by 10 would be a million x scaling [38:10]
- **Cache trade-off:** L1 caches are 32 to 64K to keep a four-cycle load to use pipeline. One more cycle for a bigger cache gains 2% but loses 5% to 7% on latency, so designers add ports (five, six or eight) and big block moves from the mid-level cache [58:54]
- **Design cost range (NRE):** About $1 to $2 million on 130 nanometers, $10 million for multiple parts on 28 nanometer, 40 on 14 nanometer, and hundreds of millions to billions on an advanced node, so a new product ranges from $2 million to $2 billion [55:52]

## Failure Modes, Incentives & Boundary Conditions
- **Disbelief is the failure:** If the law is alive and the team thinks it is dead, methodologies and architects do not prepare. At Intel some groups doubled their design team when transistors doubled because the tools did not scale [05:29]
- **Standing on the curve:** When you are hyper aware of what goes into the current innovation curve, it is easy to see it plateauing, but the next curve has moved things along over and over [13:14]
- **Expectation sets direction:** At Apple two vendors differed. One said CPU performance per clock had plateaued and the future was parallel programming and accelerators. Intel offered 5% to 10% compound annual growth. Internal plans were a core twice as fast, then another, and the Apple roadmap followed that [07:48]
- **Skeptic incentives:** The speaker finds it puzzling that Jensen, whose business is bigger and faster GPUs, says Moore's Law is dead. He repeats a second-hand story that the claim was meant to make people think the technology did not matter, and says he does not know whether it is true [08:34]
> **Extractor Note:** The skeptic names and the 12 nanometer and 7 nanometer story are hearsay as told. The speaker says "I don't know if that's true". The slide of famous skeptics is not visible in the transcript.
- **Do not let the hows constrain the whats:** Lithium looked expensive because it was sized for industrial grease uses, which was a capital problem of about $1 billion for a mine, and extraction is low technology [17:06]
- **Thermal limit at the wrong moment:** Power per operation fell, but power flux density through a square centimeter of silicon now hits thermal limits just as stacking becomes possible. The speaker says there are tricks to manage it and that he is personally confident the power wall keeps moving [18:39]
- **Verification of huge state:** A million flip-flops means in principle two to the million states. The speaker says the whole thing is not verified [32:42]
- **Software adoption threshold:** Parallelizing compilers did not work in 1985. Software communities are hard to move for 20% or 50% or even 2x, but 10x enables a different genre of computing [36:31]
- **Fixed targets versus moving targets:** For H.264 video, phones run a hardware decoder because the decoder is the fixed target, while cloud encoders are software because a small compression gain saves bandwidth. The speaker says AI training may keep evolving and inference is more simplified but still open-ended [42:02]
- **Programmable versus fixed:** Going from a fixed accelerator to a programmable thing costs around 10x per watt and performance, and an FPGA may lose another 10x. FPGAs fit low-volume special-purpose devices where there is not enough volume to justify the CapEx [48:59]
- **Reduced precision limits:** Training needs repeatability and convergence, so new algorithms are first made to work on 32-bit float, then dropped to 16-bit, while inference can be lower. Directionally, fuzzy computing is the right thing, but it has been hard to drive projects to completion that way [48:14]
- **Process versus architecture:** If architectural innovation gives 10x over the other guy, a 2x on the process is not the thing. If both have equal architecture, the process is the differentiator [57:23]
- **Uncertain bets:** On quantum computing the speaker says he has no opinion and cites a friend who said he was not sure it was not a fraud, since the results expected had not appeared [59:40]

## See the Matrix (3 Questions to Ask in the Wild)
1. When your team calls a system or technology "plateaued", is that view from people standing on one curve, and which different kind of idea could replace it?
2. If the underlying resource doubled next year (compute, data, headcount capacity), would your methods, tools and architecture scale with it, or would the work double with it?
3. Which number in your stack has scaled far less than the others (like memory latency against transistor count), and what are you spending the extra resources on to hide it?

<details>
<summary><strong>Timestamped Evidence Ledger (Click to expand)</strong></summary>

| # | Time | Claim | Verbatim Transcript Snippet |
| :--- | :--- | :--- | :--- |
| 1 | [03:58] | The speaker was told for his whole career that Moore's Law would end in 10 to 15 years. | "people have been telling me Moore's Law is dead in 10 to 15 years for my entire career" |
| 2 | [04:44] | Disbelief while the law is alive leaves teams unprepared. | "If it's alive and you think it's dead, your design teams, your methodologies, your architects aren't getting ready for the next wave of more transistors." |
| 3 | [05:29] | Intel design teams doubled because tools did not scale. | "the design team doubled when we got twice as many transistors because they had twice as much to do, and the tools didn't scale." |
| 4 | [13:14] | Accelerating return curves are cascades of diminishing ones. | "return curves are typically made out of a cascade of diminishing return curves, often of very different kinds of things" |
| 5 | [17:52] | Power efficiency improved a million x in 20 years. | "We just crossed a watt per teraflop, a million x improvement in power in 20 years." |
| 6 | [32:42] | Memory latency grew from one clock to hundreds of clocks. | "But the memory latency went from one clock of memory back in the good old days to hundreds of clocks of memory latency." |
| 7 | [32:42] | Compiler basic blocks are short. | "The compiler is generating basic blocks that average six instructions." |
| 8 | [38:56] | Belief shapes the outcome. | "If you think it's running out of gas, it will. If you think it's not, it's not going to." |
| 9 | [55:52] | Design cost on old nodes is low. | "On 130 nanometers, you can build a sophisticated device for about $1 to $2 million." |
| 10 | [58:54] | A bigger L1 cache trades a small gain for a larger latency loss. | "you get 2% on the bigger cache. Then you lose 5% to 7% on the latency." |

</details>
