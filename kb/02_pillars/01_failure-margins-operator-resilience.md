# 01 Why complex systems stay up: margins, drift and operator resilience

## Pillar System Map

```mermaid
flowchart TD
    A["Economic and workload pressure"] -->|"pushes the operating point toward limits"| B["Operating point drifts toward the accident boundary"]
    B -->|"crossings without harm"| C["Margin moves inward"]
    C -->|"random motion crosses more easily"| B
    D["Latent faults and hidden state"] -->|"fire after a delay"| E["Surprise in the system as found"]
    B -->|"leaves little room for"| E
    F["Operators monitor respond adapt learn"] -->|"hold the point back"| B
    F -->|"contain and repair"| E
    G["Designers expose controls and internals"] -->|"equip"| F
    H["Shared dependence and common mode"] -->|"turn one fault into many"| E
    I["Crash and supervised repair"] -->|"limits the damage of"| E
    E -->|"rare accident or quiet recovery"| J["Success goes unexamined"]
    J -->|"memory fades"| A
```

Read the map from the left inputs, pressure and hidden faults, to the center, where operators and supervisors absorb surprise, and follow the bottom loop to see why success erodes the margins that produced it.

## Prerequisites & Learning Objectives

**Prerequisites.** None. This is a starting pillar.
The pillar that builds on it is [Isolation, concurrency and crash-and-repair architecture](02_isolation-concurrency-crash-repair.md).

- After this chapter you can explain why the right question about a complex system is why accidents are so few, and not why they are so many.
- After this chapter you can describe the operating point, the three boundaries and the marginal boundary, and predict how unpunished crossings move the margin.
- After this chapter you can separate the system as imagined from the system as found, and name a latent fault that only the second view reveals.
- After this chapter you can contrast reliability built at design time with resilience made by operators, and say what a designer must expose to support it.
- After this chapter you can state why independence assumptions, silent wrong values and shared dependence defeat naive replication.

## Bedrock Axioms & Progressive Mental Architecture

**Axiom 1. The surprise is how few accidents occur, so success is the object of study.**
Cook says the talk is about how complex systems do not fail, because success is rarely examined, and that the surprise is that accidents are so few: [Velocity 2012: Richard Cook, "How Complex Systems Fail"](../01_talks/2d3534379e_velocity-2012-richard-cook-how-complex-systems-fail.md) [00:53] and [Velocity 2012: Richard Cook, "How Complex Systems Fail"](../01_talks/2d3534379e_velocity-2012-richard-cook-how-complex-systems-fail.md) [02:30].
His 2013 talk makes the same turn: old models ask why accidents happen, new models ask why they do not, [Velocity NY 2013: Richard Cook, "Resilience In Complex Adaptive Systems"](../01_talks/973696ba3c_velocity-ny-2013-richard-cook-resilience-in-complex-adaptive.md) [16:23].
Everything below rests on this reversal.
If accidents were the default, a design review would be enough.
Because they are rare, something other than the design must be doing the work.

**Axiom 2. The system as found is not the system as imagined, and reasonable parts hide delayed faults.**
Imagined systems are static and deterministic, found systems are dynamic, stochastic and always under maintenance, [Velocity 2012: Richard Cook, "How Complex Systems Fail"](../01_talks/2d3534379e_velocity-2012-richard-cook-how-complex-systems-fail.md) [16:26].
The mean time between maintenance is zero, [Velocity 2012: Richard Cook, "How Complex Systems Fail"](../01_talks/2d3534379e_velocity-2012-richard-cook-how-complex-systems-fail.md) [15:40].
The infusion pump story shows the consequence: a mandatory upgrade time set one year ahead made pumps refuse commands on the anniversary, [Velocity 2012: Richard Cook, "How Complex Systems Fail"](../01_talks/2d3534379e_velocity-2012-richard-cook-how-complex-systems-fail.md) [08:41].
Any test in the first year sees nothing wrong.
Many installed features are not tried for years and then do not work as advertised, [Velocity 2012: Richard Cook, "How Complex Systems Fail"](../01_talks/2d3534379e_velocity-2012-richard-cook-how-complex-systems-fail.md) [11:00].
Godbolt's service shows the same shape in a volunteer system: an edge cache change looked fine from the nearest edge and was found broken 8 hours and 14 minutes later, [CppCon 2019: Matt Godbolt “Compiler Explorer: Behind The Scenes”](../01_talks/24d403c263_cppcon-2019-matt-godbolt-compiler-explorer-behind-the-scenes.md) [48:44].

**Axiom 3. Pressure moves the operating point toward the accident boundary, and harmless crossings move the margin, not the boundary.**
Every system operates at its capacity once an improvement arrives, [Velocity NY 2013: Richard Cook, "Resilience In Complex Adaptive Systems"](../01_talks/973696ba3c_velocity-ny-2013-richard-cook-resilience-in-complex-adaptive.md) [00:47].
Management pressure pushes the point away from the economic failure boundary, and the push grows as the point nears it, [Velocity NY 2013: Richard Cook, "Resilience In Complex Adaptive Systems"](../01_talks/973696ba3c_velocity-ny-2013-richard-cook-resilience-in-complex-adaptive.md) [07:47].
The vectors add and the point drifts toward the accident boundary, [Velocity NY 2013: Richard Cook, "Resilience In Complex Adaptive Systems"](../01_talks/973696ba3c_velocity-ny-2013-richard-cook-resilience-in-complex-adaptive.md) [08:35].
Even an accident does not permanently change the economic push, [Velocity NY 2013: Richard Cook, "Resilience In Complex Adaptive Systems"](../01_talks/973696ba3c_velocity-ny-2013-richard-cook-resilience-in-complex-adaptive.md) [09:22].
We know little about the accident boundary because accidents are few, [Velocity NY 2013: Richard Cook, "Resilience In Complex Adaptive Systems"](../01_talks/973696ba3c_velocity-ny-2013-richard-cook-resilience-in-complex-adaptive.md) [12:27].
So people see the margin crossed without harm and move it inward, while the accident boundary stays put, [Velocity NY 2013: Richard Cook, "Resilience In Complex Adaptive Systems"](../01_talks/973696ba3c_velocity-ny-2013-richard-cook-resilience-in-complex-adaptive.md) [14:48].
Random motion of the point then makes a crossing more likely, [Velocity NY 2013: Richard Cook, "Resilience In Complex Adaptive Systems"](../01_talks/973696ba3c_velocity-ny-2013-richard-cook-resilience-in-complex-adaptive.md) [15:33].
This axiom rests on Axiom 1: the rarity of accidents is what hides the boundary and invites the drift.

**Axiom 4. In the short run, safety is made by operators who monitor, respond, adapt and learn, and designers must equip them.**
Resilience is concentrated in the operator community, [Velocity NY 2013: Richard Cook, "Resilience In Complex Adaptive Systems"](../01_talks/973696ba3c_velocity-ny-2013-richard-cook-resilience-in-complex-adaptive.md) [04:42].
Safety campaigns have almost no effect on the operating point, [Velocity NY 2013: Richard Cook, "Resilience In Complex Adaptive Systems"](../01_talks/973696ba3c_velocity-ny-2013-richard-cook-resilience-in-complex-adaptive.md) [10:09].
Cook defines resilience as the combination of monitoring, responding, adapting and learning, [Velocity 2012: Richard Cook, "How Complex Systems Fail"](../01_talks/2d3534379e_velocity-2012-richard-cook-how-complex-systems-fail.md) [18:00].
Reliability is design-time stiffness and layers, resilience is withstanding transients and handling situations never considered, [Velocity 2012: Richard Cook, "How Complex Systems Fail"](../01_talks/2d3534379e_velocity-2012-richard-cook-how-complex-systems-fail.md) [20:21].
The pump fault was a 20-minute hiccup with a technician and, in Cook's counterfactual, a total outage after 7 or 8 hours without one, [Velocity 2012: Richard Cook, "How Complex Systems Fail"](../01_talks/2d3534379e_velocity-2012-richard-cook-how-complex-systems-fail.md) [09:29].
So the design agenda is to expose controls and show lift points, [Velocity 2012: Richard Cook, "How Complex Systems Fail"](../01_talks/2d3534379e_velocity-2012-richard-cook-how-complex-systems-fail.md) [22:38], and to trust operators with the controls, [Velocity 2012: Richard Cook, "How Complex Systems Fail"](../01_talks/2d3534379e_velocity-2012-richard-cook-how-complex-systems-fail.md) [23:26].
This rests on Axioms 2 and 3: hidden faults and drift are the situations operators absorb.

**Axiom 5. Failure cannot be removed, so independence assumptions, silent errors and shared dependence decide how far a fault travels.**
Armstrong holds that failure and inconsistency can never be eliminated, [The Do's and Don'ts of Error Handling • Joe Armstrong • GOTO 2018](../01_talks/fc4a6d2d10_the-do-s-and-don-ts-of-error-handling-joe-armstrong-goto-201.md) [03:23].
His replication arithmetic, 10 to the minus 3 becoming 10 to the minus 6 for two units, holds only if failures are independent, [The Do's and Don'ts of Error Handling • Joe Armstrong • GOTO 2018](../01_talks/fc4a6d2d10_the-do-s-and-don-ts-of-error-handling-joe-armstrong-goto-201.md) [01:49].
Wilson cites the Nile record, where the 100-year flood and drought came about once every 15 years, to argue that failures are correlated, ["Testing Distributed Systems w/ Deterministic Simulation" by Will Wilson](../01_talks/1f0cdbfa8e_testing-distributed-systems-w-deterministic-simulation-by-wi.md) [25:30].
Geer names dependence on expectations of system state as the root of risk and says unbounded dependence invites common mode failure, [Cybersecurity as Realpolitik by Dan Geer presented at Black Hat USA 2014](../01_talks/3b92fecad4_cybersecurity-as-realpolitik-by-dan-geer-presented-at-black.md) [50:28] and [Cybersecurity as Realpolitik by Dan Geer presented at Black Hat USA 2014](../01_talks/3b92fecad4_cybersecurity-as-realpolitik-by-dan-geer-presented-at-black.md) [51:13].
Armstrong adds that silent and deadly errors, wrong results without a crash, are worse than noisy ones, [The Do's and Don'ts of Error Handling • Joe Armstrong • GOTO 2018](../01_talks/fc4a6d2d10_the-do-s-and-don-ts-of-error-handling-joe-armstrong-goto-201.md) [32:58].
Demon Horde Sort states the design attitude: later steps trusting earlier ones is the weakness, [Robust-first computing: Demon Horde Sort (full version)](../01_talks/df397a54d7_robust-first-computing-demon-horde-sort-full-version.md) [02:22].
This rests on Axiom 4: the operators and the architecture are the answer to faults that cannot be designed away.

## Genuine Tensions, Regime Boundaries & Broken Binaries

**Tension 1: human adaptation versus automated repair.**
Cook locates resilience in people who adapt the system as found, and says designers who make it impossible for people to act are working against resilience, [Velocity 2012: Richard Cook, "How Complex Systems Fail"](../01_talks/2d3534379e_velocity-2012-richard-cook-how-complex-systems-fail.md) [23:26].
Armstrong puts repair in the architecture: a tiny error kernel of about 200 lines that must be correct, [The Do's and Don'ts of Error Handling • Joe Armstrong • GOTO 2018](../01_talks/fc4a6d2d10_the-do-s-and-don-ts-of-error-handling-joe-armstrong-goto-201.md) [22:49], and crash then let a supervisor fix it, [The Do's and Don'ts of Error Handling • Joe Armstrong • GOTO 2018](../01_talks/fc4a6d2d10_the-do-s-and-don-ts-of-error-handling-joe-armstrong-goto-201.md) [25:54].
The cards label both talks Complex regime.
Armstrong also says the amount of engineering follows the cost of failure, a 500 million dollar launch against streaming music that stops for 30 seconds, [The Do's and Don'ts of Error Handling • Joe Armstrong • GOTO 2018](../01_talks/fc4a6d2d10_the-do-s-and-don-ts-of-error-handling-joe-armstrong-goto-201.md) [18:56].
Where the failure is a known class and the repair is a restart, the supervisor wins.
Where the surprise is a novel condition, such as the pump anniversary, only the human response is shown in these cards.

> **Synthesis Note:** A supervisor can be read as a fixed, pre-built operator response for failures that were anticipated. Cook's resilience covers the failures nobody anticipated. The cards do not state this link. It is my reading, and it removes the binary of people versus automation: automate the known repair, and keep controls open for the unknown one.

**Tension 2: rules and policy versus operator-held safety.**
Cook says campaigns and new rules have almost no lasting effect on the operating point, [Velocity NY 2013: Richard Cook, "Resilience In Complex Adaptive Systems"](../01_talks/973696ba3c_velocity-ny-2013-richard-cook-resilience-in-complex-adaptive.md) [10:09].
Geer proposes mandatory reporting above a severity threshold, liability clauses and a finite life for embedded systems, [Cybersecurity as Realpolitik by Dan Geer presented at Black Hat USA 2014](../01_talks/3b92fecad4_cybersecurity-as-realpolitik-by-dan-geer-presented-at-black.md) [17:12] and [Cybersecurity as Realpolitik by Dan Geer presented at Black Hat USA 2014](../01_talks/3b92fecad4_cybersecurity-as-realpolitik-by-dan-geer-presented-at-black.md) [35:06].
Exhortation to work harder fails.
Rules that change what is visible or who bears cost are a different kind of intervention.
Whether such policy shifts the operating point is Not established by these sources.

**Tension 3: detect the damage versus rebuild without detecting.**
Armstrong's rule when unsure is to log to stable storage and crash, [The Do's and Don'ts of Error Handling • Joe Armstrong • GOTO 2018](../01_talks/fc4a6d2d10_the-do-s-and-don-ts-of-error-handling-joe-armstrong-goto-201.md) [26:40].
Demon Horde Sort says a system that keeps recreating itself does not need to detect damage, [Robust-first computing: Demon Horde Sort (full version)](../01_talks/df397a54d7_robust-first-computing-demon-horde-sort-full-version.md) [21:42].
Armstrong's approach needs detection and a place to read the reason afterwards.
The Demon Horde approach pays in speed: after losing two thirds of the machine the grid jams and recovers slowly, [Robust-first computing: Demon Horde Sort (full version)](../01_talks/df397a54d7_robust-first-computing-demon-horde-sort-full-version.md) [23:15].
Demon Horde also accepts a close answer, and says exactness is the second concern, [Robust-first computing: Demon Horde Sort (full version)](../01_talks/df397a54d7_robust-first-computing-demon-horde-sort-full-version.md) [02:22].
That fits a task where an approximate result is acceptable.
It does not fit a task where a silent wrong value is the worst outcome, which is Armstrong's concern.

**Tension 4: test the imagined system or watch the found one.**
Cook says reviews after failure are done in the system as imagined and explain little, [Velocity 2012: Richard Cook, "How Complex Systems Fail"](../01_talks/2d3534379e_velocity-2012-richard-cook-how-complex-systems-fail.md) [16:26].
Wilson runs production code in a simulator that injects faults on purpose, and says the lab must find more bugs per CPU hour than customers, ["Testing Distributed Systems w/ Deterministic Simulation" by Will Wilson](../01_talks/1f0cdbfa8e_testing-distributed-systems-w-deterministic-simulation-by-wi.md) [21:38].
The boundary is Wilson's own: the simulation is only as good as the team's understanding of what the OS and hardware do, ["Testing Distributed Systems w/ Deterministic Simulation" by Will Wilson](../01_talks/1f0cdbfa8e_testing-distributed-systems-w-deterministic-simulation-by-wi.md) [31:42].
Power cuts on real hardware found a missing fsync in an installer, ["Testing Distributed Systems w/ Deterministic Simulation" by Will Wilson](../01_talks/1f0cdbfa8e_testing-distributed-systems-w-deterministic-simulation-by-wi.md) [34:01].

**Tension 5: open internals versus black boxes.**
Cook says hiding detail in layers of abstraction has run its course, because reasoning about a running system requires knowing what is inside, [Velocity 2012: Richard Cook, "How Complex Systems Fail"](../01_talks/2d3534379e_velocity-2012-richard-cook-how-complex-systems-fail.md) [22:38].
Armstrong says two black boxes are equivalent if the same inputs give the same observed outputs, and the boundary matters, not the language inside, [The Do's and Don'ts of Error Handling • Joe Armstrong • GOTO 2018](../01_talks/fc4a6d2d10_the-do-s-and-don-ts-of-error-handling-joe-armstrong-goto-201.md) [38:27].

> **Synthesis Note:** The two claims address different jobs. Armstrong's boundary view serves contract checking between parts. Cook's open view serves an operator at 3:00 in the morning. A system can have a checked boundary and open internals at the same time.

**False trade-offs a better design removes.**

> **Synthesis Note:** Reliability against resilience is a false choice. Layers and redundancy are fine when failures are independent, and the cards show when they are not: correlated failure, ["Testing Distributed Systems w/ Deterministic Simulation" by Will Wilson](../01_talks/1f0cdbfa8e_testing-distributed-systems-w-deterministic-simulation-by-wi.md) [25:30], and redundant copies of the same software failing under identical conditions, [Cybersecurity as Realpolitik by Dan Geer presented at Black Hat USA 2014](../01_talks/3b92fecad4_cybersecurity-as-realpolitik-by-dan-geer-presented-at-black.md) [51:13]. Design-time reliability plus open controls for operators costs little extra and covers both cases. Safety against efficiency is also false at the level of the process: if a gain is spent back on efficiency, [Velocity NY 2013: Richard Cook, "Resilience In Complex Adaptive Systems"](../01_talks/973696ba3c_velocity-ny-2013-richard-cook-resilience-in-complex-adaptive.md) [07:47], then a fixed margin that the system watches, not a margin that people judge by feel, keeps the gain.

## Worked Example + Counterexample

**Worked example: an edge cache change at bedtime.**
Godbolt's request path runs through CloudFront, a load balancer and between two and seven production nodes, [CppCon 2019: Matt Godbolt “Compiler Explorer: Behind The Scenes”](../01_talks/24d403c263_cppcon-2019-matt-godbolt-compiler-explorer-behind-the-scenes.md) [37:12].
Apply the axioms step by step.

1. **Axiom 2.** The change was reloaded and looked fine, because the nearest edge had not updated, [CppCon 2019: Matt Godbolt “Compiler Explorer: Behind The Scenes”](../01_talks/24d403c263_cppcon-2019-matt-godbolt-compiler-explorer-behind-the-scenes.md) [48:44]. The check was done in the system as imagined, one layer, one place.
2. **Axiom 4.** Cook's pump counterfactual says a fault stays small when someone is present and can touch the controls, [Velocity 2012: Richard Cook, "How Complex Systems Fail"](../01_talks/2d3534379e_velocity-2012-richard-cook-how-complex-systems-fail.md) [09:29]. Godbolt went to bed and woke 8 hours and 14 minutes later to a site on fire. The detection window was the sleeping window.
3. **Axiom 5.** During an s3 outage the Amazon status page also depended on s3 and the CloudFront cache and kept saying everything was fine, [CppCon 2019: Matt Godbolt “Compiler Explorer: Behind The Scenes”](../01_talks/24d403c263_cppcon-2019-matt-godbolt-compiler-explorer-behind-the-scenes.md) [51:00]. The instrument shared a dependence with the thing it measured.
4. **Repair.** Godbolt's release path is a pointer: a node asks who it is and which version to run, then restarts slowly in rolling fashion, [CppCon 2019: Matt Godbolt “Compiler Explorer: Behind The Scenes”](../01_talks/24d403c263_cppcon-2019-matt-godbolt-compiler-explorer-behind-the-scenes.md) [41:03].

> **Synthesis Note:** From these facts, a check made from several places, and a monitor that does not share the cache with the service it watches, would have shortened the 8 hour window. The card does not say Godbolt added these.

**Counterexample: the drift model does not explain the credit drain.**
The same site lost its bandwidth credits after an operating system upgrade changed NFS cache defaults, used up in 10 days with no monitoring, [CppCon 2019: Matt Godbolt “Compiler Explorer: Behind The Scenes”](../01_talks/24d403c263_cppcon-2019-matt-godbolt-compiler-explorer-behind-the-scenes.md) [50:14].
Try the Cook 2013 story on it: pressure pushes the point toward the boundary, harmless crossings move the margin, operators hold the point back.
Each step fails to fit.
The cause was a step change from a default, not slow drift, and the cards show no economic or workload pressure behind it.
There was no margin that people had judged conservative, because nobody was watching the credit balance.
Operators cannot monitor or adapt to a quantity that nothing reports.
Cook's own limit applies too: the 2013 talk does not present evidence for software operations, which is Not established by that source, [Velocity NY 2013: Richard Cook, "Resilience In Complex Adaptive Systems"](../01_talks/973696ba3c_velocity-ny-2013-richard-cook-resilience-in-complex-adaptive.md) [01:34].
The lesson is a boundary on the model: drift explains erosion by repeated, visible crossings.
A silent drain with no signal is a different failure, closer to Armstrong's silent errors, [The Do's and Don'ts of Error Handling • Joe Armstrong • GOTO 2018](../01_talks/fc4a6d2d10_the-do-s-and-don-ts-of-error-handling-joe-armstrong-goto-201.md) [32:58], and it needs a monitor before any operator can act.

## Prediction & Applied Drills

**D1 (prediction).** A team sets a queue depth alert at a level it believes is conservative. Over several months the queue crosses it dozens of times and nothing breaks, so the team raises the threshold. Before you check any source, predict what happens to the real accident boundary, what happens to the chance that a normal random swing in load lands on an accident, and what forgetting does to the memory of the last outage.

**D2 (applied).** Pick a real system you run or study. List every setting with a time threshold, such as an expiry, a mandatory upgrade date, a credit balance or a quota, and mark which of them nobody has exercised since install. For each item that has no alert, redesign the system so that someone learns of it before the threshold fires, and say who that person is.

**D3 (prediction).** A site replaces every unit of one device on the same day, and each unit stores a setting, chosen at install, that takes effect one year later. Predict when the first failure appears, how quickly the count of failed units grows after it, and how the outcome differs between a site with a technician on shift and a site with none.

**D4 (applied).** Take a post-incident report from a system you know. Sort each sentence into the system as imagined, such as diagrams, fault trees or design intent, and the system as found, such as what operators watched, changed and learned. Rewrite the report so that the second group is complete.

**D5 (prediction).** Three replicas of the same software each fail with probability 10 to the minus 3 in a time window. Predict the joint failure probability if failures are independent. Then predict it if one flaw in the shared code fires under identical conditions in all three, and say which assumption the first number depended on.

**D6 (applied).** You must ship a configuration change to a service behind a cache layer and a load balancer, and you will be asleep when the layers finish updating. Design the verification and the alerting for this change, including where each check runs and whether the monitor depends on anything the service depends on.

**D7 (prediction).** A component finds that an internal invariant is false. Three choices exist: ignore it, repair the state in place, or write the reason to stable storage and stop so another process restarts it. Predict which choice makes matters worse, which one is safe only under a stated condition about how the processes are arranged, and what a wrong value that raised no error would change in your answer.
