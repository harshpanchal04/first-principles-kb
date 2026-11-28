# Robust-first computing: Demon Horde Sort (full version)
**Speaker:** Not established by this source | **Duration:** 27:13 | **URL:** https://www.youtube.com/watch?v=helScS3coAE | **Captions:** auto-en | **Visual Dependency:** high | **Schema:** C | **System Regime:** Complex

> **Core Thesis:** Computation should give a close answer and keep rebuilding itself rather than trust earlier steps to be right; local elements that each make data slightly better, on a spatial grid with no center, yield a sorter that recovers from damage.

## Visual Map (Parts -> Connections -> Pattern)
```mermaid
flowchart TD
    A["Correctness and efficiency culture"] -->|"trusts earlier steps"| B["Bug or attacker breaks the assumption"]
    B -->|"motivates"| C["Robust first computing"]
    C --> D["Grid of sites with local event windows"]
    D --> E["Dreg keeps the grid about one third full"]
    E -->|"supplies res"| F["Sorters convert res into more sorters"]
    F -->|"small local swaps"| G["Data drifts toward sorted order"]
    G -->|"damage is erased and refilled"| E
```

| Conventional Assumption | First-Principles Reality | Concrete Story / Proof Anchor |
| :--- | :--- | :--- |
| A program must first be correct, then efficient. | Being robust matters more than being correct. A close answer beats no answer. | The speaker states that it is more important to be robust than to be correct, and notes that under correctness and efficiency only, the idea of getting close does not come up [01:36] |
| A computation needs a central processor and a global address space. | Each atom sees only its own event window, with itself at 0 0 and no global origin. | The event window holds 41 sites, all within city block distance four [05:27] |
| A sorter must do the whole sorting job to be useful. | Each sorter only makes things a little better, like a bucket brigade, using a threshold set by whoever passed through just before. | A sorter copies the 79 down into an empty spot, erases the old copy, then sets its threshold to 79 [13:15] |
| Damage to memory or hardware must be prevented or detected. | A system that continually recreates itself does not need to detect damage. Bad atoms are erased and refilled. | X-rays flip about a third of a percent of bits, and blowing away two thirds of the machine is still recovered from [23:15] |

## Core Mechanics & Invariants
- **Failure of trust in the later step:** In the correctness and efficiency approach, later steps trust that earlier steps got it right and that nothing changed in between. A bug, an attacker or hardware unreliability breaks that assumption, and the question of how bad the result could get never comes up [02:22]
> **Extractor Note:** The captions render the phrase "correctness and efficiency only" as "CEO". The meaning "correctness and efficiency only" is inferred from the context at [00:49] and [01:36].

- **Architecture goal:** Many processing units spread out in space replace one central processing unit. The aim is to scale the model indefinitely, with parts being added while it runs and some fraction always being repaired or failing, so the computations must be inherently robust [03:08]
- **Grid and atoms:** The Movable Feast is a two-dimensional grid of sites. Each site holds dozens or perhaps hundreds of bits, not kilobytes, and has some processing power. A site is empty or holds one atom, for example a dreg, short for dynamic regulator [03:55]
- **Event window:** An atom has no global origin. Indexing is relative to itself. The window has 41 sites, all within city block distance four. The atom can read and write the window freely during its event [05:27]
- **Parallel events:** Many events can run at once as long as none of their event windows overlap [06:13]
- **Dreg rule:** Dreg looks in one random direction. If the site is empty, it creates a res with low odds, or with very low odds another dreg. If the site is occupied, it picks a different probability and may erase whatever is there. At the end of the step it considers diffusing one square [07:01]
- **Space regulation invariant:** The odds make erasing twice as likely as creating, so the grid settles with roughly a third of the sites occupied, a little above a third at equilibrium, near 35 percent [09:22]
- **Why regulation matters:** Parallel computing has to deal with deadlock and crowding. The dreg layer keeps the world about one third full. If it is fuller, dregs see occupied spots and erase more. If it is emptier, they create more [10:08]
- **Building on the base:** A sorter converts any res it sees into more sorters. Res then almost never remains visible. The population of sorters stays under control because it can only grow as large as the supply of res [11:41]
- **Sorting step:** The sorter carries a threshold. Data atoms carry a number, 0 to a million in the demo. Sorting runs right to left, with small numbers up and big numbers down. The sorter finds a bigger number above or a smaller number below, copies it to an empty spot, erases the original, and sets its threshold to the value it moved [13:15]
- **Why a local step is safe:** The threshold was set by an atom that passed through recently. A number bigger than the threshold should lie lower, given the spatial assumption of right to left, small up and big down [14:01]
- **Layout:** Eggs of two sorters and two dregs sit at regular intervals. Input atoms on the right generate random data. Output atoms on the left remove and score the data. The sorters in the middle are the demon horde, named after Maxwell's demon [15:33]
- **Avoiding a single point of failure:** The input grid spreads by placing a new input atom wherever one should be and is missing. The output grid becomes a denser row of two. A lone input and output would clog and be a single point of failure [16:20]
- **Metrics:** Sorting error is how many positions an item is off, scored in groups of 500. Categorical error counts items more than eight positions off. Delivery rate compares items injected with items removed. When the machine works well, delivery rate averages about 100 percent [18:38]
- **No exact definition of correct:** The output grid scores against an assumed range of 0 to a million. If the input produces a run of values below 800,000, the sorters push them to the bottom and score error. The speaker says the formulation is not exactly amenable to a perfectly correct solution, yet it still shows whether things get closer or further away [20:55]
- **Continual recreation:** The system keeps recreating itself, instead of doing something once, remembering it and trusting it. After x-rays, a nuke in a corner, or a blow removing two thirds of the machine, the output grid reestablishes itself, sorters and dregs diffuse back in, and the machine rebuilds [22:28]
- **Width trade-off:** The grid is a little more than twice as wide as it is high. A large datum starting at the upper right must cross to the bottom to be sorted, so width affects sorting quality [24:04]
- **Sorter colors by threshold:** Near the input grid the colors vary widely. Toward the left they become more uniform, as sorters make finer distinctions such as between 800K and 830K [24:49]
- **Element attitude:** Each element should assume the others are trying but may not be perfect. The sorter does not try to get the correct answer. It tries to give a little better than it gets [26:25]

### Visual Gaps to Watch Directly
- [04:42] The look of the grid and a dreg atom, and the fading edges that signal no global origin. The transcript gives only the speaker's verbal description.
- [05:27] The diamond shaped event window of 41 sites. The shape and overlap rule are easier to see than to hear.
- [12:27] The cartoon of the sorter world, with the four two by two areas, the threshold, and the 79 and 24 atoms. The transcript cannot show which spot is empty and which are occupied.
- [17:05] The warm up of the large grid, with input atoms spreading, yellow res remaining, and the occupied density passing a third. The live counters are only partly read aloud.
- [22:28] The effect of x-rays, the nuke and the two thirds blast on the grid. The speaker narrates the recovery, but the visual pattern of data piling at the leading edge of the damage is not captured.
- [24:49] The threshold colored view of the sorters. The color gradient from varied to uniform is shown on screen.

## Failure Modes, Incentives & Boundary Conditions
- **Slow warm up:** Early in the large run the input grid is clogged, little data has reached the output, and occupancy is above its settled level at 177 percent of the entire grid, as the speaker reads it. The sorting error starts at seven positions and falls to five, then about three and a half. The machine takes a while to settle [17:52]
> **Extractor Note:** The speaker reads "177%" for occupancy while also saying the machine will settle near 35 percent. A figure above 100 percent for a grid occupancy is odd. It may be a caption error or a different counter. Check the screen.

- **Damage hurts the score first:** Sorting error rises after x-rays. The occupied density drops because corrupted bits can make sorters or data into illegal atom types, which are erased. The system recovers [22:28]
- **Large damage costs more time:** After blowing away two thirds of the machine, the categorical error goes up to a third and the sorting error is terrible. The grid jams. Recovery takes longer, and the sorting grid is somewhat anemic even after it has mostly recovered [23:15]
- **Geometry limits quality:** Because data must cross the grid, width limits how well it sorts. Removing space makes performance degrade. The speaker says the hard coded input and output grids are a hack, and a movable bag would be better [25:36]
- **Skewed input has no clean answer:** A run of values all below 800,000 pushes sorters to send them to the bottom. The scoring assumes a range the input need not follow [20:55]
- **Boundary of the claim:** The thing computed is a close answer under a spatial assumption. The speaker says that being exact is the second concern, to try for after being in the ballpark [02:22]
- **Resources bound growth:** The sorters can only multiply while res exists, so a population of sorters is capped by the res supply and the dreg rule. This is the incentive that keeps competing elements in check [11:41]

## See the Matrix (3 Questions to Ask in the Wild)
1. If one earlier stage of this pipeline silently produced a wrong value, how many later stages would trust it without checking, and how bad would the final result get?
2. Does this system keep rebuilding or refreshing its own state, or does it compute something once, store it and trust it from then on?
3. Which component is a single point of failure for input or output, and can the system grow replacements for it automatically when it is damaged?

<details>
<summary><strong>Timestamped Evidence Ledger (Click to expand)</strong></summary>

| # | Time | Claim | Verbatim Transcript Snippet |
| :--- | :--- | :--- | :--- |
| 1 | [01:36] | Robustness ranks above correctness. | "it's more important to be robust than it is to be correct" |
| 2 | [01:36] | Correctness first designs rely on later steps trusting earlier ones. | "the later steps trust that the earlier steps got it right and that nothing changed in between" |
| 3 | [05:27] | The grid has no global coordinates. | "there is no Global origin on this grid there's no z00 that's why the grid Fades out at the edges" |
| 4 | [05:27] | The event window is small and measured in city block distance. | "there's 40 1 sites total uh uh they are all within a distance of four counting in city block distance" |
| 5 | [09:22] | The dreg odds hold the grid near a third occupied. | "twice as likely to destroy as to create and that tends to make it float around a third of the sites in the grid occupied" |
| 6 | [13:15] | A sorter moves a data atom by copying it and erasing the original. | "take the 79 atom copy him down to this empty spot erase him from where he used to be" |
| 7 | [13:15] | The sorter updates its threshold after a move. | "the sorder updates its threshold to be the value of the atom it just moved" |
| 8 | [19:23] | A working machine delivers about as much as is injected. | "if the machine is working well the delivery rate on average will be essentially 100%" |
| 9 | [21:42] | The system continually recreates itself, which gives its robustness. | "here we are continually in the process of recreating ourselves so if something gets screwed up" |
| 10 | [26:25] | Each element gives a little better than it gets. | "computational elements that give a little better than they get like the sord of doesn't try to get the correct answer" |

</details>
