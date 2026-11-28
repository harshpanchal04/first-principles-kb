# 08 Physical limits, scaling laws and growth curves

## Pillar System Map

```mermaid
flowchart TD
    A["Exponent of the growth law"] -->|"below one"| B["Bounded sigmoidal growth"]
    A -->|"above one"| C["Finite time singularity"]
    C -->|"avoided only by"| D["Innovation reset"]
    D -->|"each cycle is shorter"| C
    E["Cascade of diminishing return curves"] -->|"replaces each visible limit"| D
    F["Physical density limits"] -->|"cap the speed of substitution"| G["Slow energy transition"]
    H["Improvement rate differs by domain"] -->|"electronics fast and energy slow"| G
    H -->|"early technologies look exponential"| E
    I["Unit cost of a component"] -->|"sets which design is feasible"| J["Choice of speedup lever"]
    K["One idea that changes the cost class"] -->|"can beat any hardware wait"| J
    L["Hardware gains"] -->|"dominate unless latency binds"| J
    E -->|"supplies"| L
```

Read the map from the three left-hand roots (exponent, density, improvement rate) toward the two outcomes, a bounded or collapsing growth path and a choice of speedup lever.

## Prerequisites & Learning Objectives

**Prerequisites:** none. This is a starting pillar, and no other pillar builds on it.

**Learning objectives**

- After this chapter you can read a scaling exponent and say whether growth levels off or runs toward a finite time singularity.
- After this chapter you can explain why a yearly improvement rate measured in one domain cannot be moved into another domain.
- After this chapter you can use power density and energy density to test whether a proposed substitution can happen quickly.
- After this chapter you can tell a cascade of diminishing return curves from a single curve that has reached its end.
- After this chapter you can rank hardware waiting, language choice, algorithm choice and one new idea as speedup levers, and name the regime where the ranking flips.
- After this chapter you can compute the total effect of a per-unit gain against growth in volume.

## Bedrock Axioms & Progressive Mental Architecture

**Axiom 1. A growth law is decided by one exponent, and the line at exponent one separates two different futures.**
West plots metabolic rate against body mass on a log log plot and finds a slope near 3/4, so a bigger organism gets an economy of scale [Geoffrey West on COMPLEXITY](../01_talks/0cd6d23b58_geoffrey-west-on-complexity.md) [11:58].
The same equation has a phase transition at beta equal 1: below one the growth is bounded and sigmoidal, above one it is super exponential with a finite time singularity [Geoffrey West on COMPLEXITY](../01_talks/0cd6d23b58_geoffrey-west-on-complexity.md) [31:29].
Everything later in the chapter asks which side of that line a system sits on.

**Axiom 2. An exponent is a property of a domain, not of "technology".**
West finds city infrastructure near 0.85 and wages, patents and crime near 1.15, in the same countries [Geoffrey West on COMPLEXITY](../01_talks/0cd6d23b58_geoffrey-west-on-complexity.md) [26:02] [Geoffrey West on COMPLEXITY](../01_talks/0cd6d23b58_geoffrey-west-on-complexity.md) [27:35].
Smil states the same point for improvement rates: chip components doubled every 2 years, while steam turbine efficiency, light, steel and crop yields improve by about 1.5 to 3 percent a year [Václav Smil at Driva Climate Investment Meeting 2019](../01_talks/042978b843_vaclav-smil-at-driva-climate-investment-meeting-2019.md) [20:47].
Axiom 2 rests on Axiom 1: a rate that sits in a different exponent regime cannot be copied into another system.

**Axiom 3. Exponential growth is a sign of an early technology, and early curves bend.**
Wilson shows three graphs that look like Moore's law but are productivity, steam engine efficiency and industrial diamonds, and concludes that exponential growth is easy when the technology is primitive [Autonomous Testing and the Future of Software Development - Will Wilson](../01_talks/dbc4c7e521_autonomous-testing-and-the-future-of-software-development-wi.md) [02:26].
This follows from Axioms 1 and 2: a curve with a fast rate in one domain is a stage, and a stage ends on a limit.

**Axiom 4. A visible limit usually ends one curve and starts another of a different kind.**
Keller says an accelerating return curve is made of a cascade of diminishing return curves, often of very different kinds of things [Jim Keller: Moore’s Law is Not Dead](../01_talks/15fc271324_jim-keller-moores-law-is-not-dead.md) [13:14].
His lithography story shows the mechanism: the wavelength limit was worked around by correcting the pattern on the mask, which he says gave something like 20 to 50x [Jim Keller: Moore’s Law is Not Dead](../01_talks/15fc271324_jim-keller-moores-law-is-not-dead.md) [20:57].
West's reset rule has the same form for societies: approaching the singularity requires a major innovation that sets a new boundary condition [Geoffrey West on COMPLEXITY](../01_talks/0cd6d23b58_geoffrey-west-on-complexity.md) [33:03].

**Axiom 5. A cascade needs a replacement that exists in physical terms, and physical density decides whether it exists.**
Smil measures power density in watts per square meter, and says the move to biofuels, wind and solar moves the system down in power density for the first time [Václav Smil at Driva Climate Investment Meeting 2019](../01_talks/042978b843_vaclav-smil-at-driva-climate-investment-meeting-2019.md) [05:25].
His container ship case multiplies capacity by range and gets a factor of 72,000, four orders of magnitude between an all-electric ship and the real one [Václav Smil at Driva Climate Investment Meeting 2019](../01_talks/042978b843_vaclav-smil-at-driva-climate-investment-meeting-2019.md) [26:10].
Axiom 4 says a new curve can appear. Axiom 5 says the new curve must clear a density gap before it can carry the load.

**Axiom 6. Unit cost sets the design, and a gain per unit is not a gain in total.**
Dahl gives the unit costs of a Node process, 13 megabytes at minimum, against about 1 kilobyte for a connection [Ryan Dahl - History of Node.js](../01_talks/34e720c7f6_ryan-dahl-history-of-node-js.md) [48:09].
Smil gives the volume side: a 787 uses about 70 percent less energy per passenger kilometre, and total flying still rose from about 0.2 to about 6 trillion passenger kilometres [Václav Smil at Driva Climate Investment Meeting 2019](../01_talks/042978b843_vaclav-smil-at-driva-climate-investment-meeting-2019.md) [36:15].
Armstrong then ranks the levers: better algorithms about a factor of six, a language change from Prolog to C about fifty, and waiting for hardware a thousand per ten years [Joe Armstrong - Keynote: The Forgotten Ideas in Computer Science - Code BEAM SF 2018](../01_talks/13e23c7caf_joe-armstrong-keynote-the-forgotten-ideas-in-computer-scienc.md) [30:40].
Knuth names the exception: one good idea can remove six orders of magnitude of cost [Oral History of Donald Knuth Part 1](../01_talks/7d767c7a79_oral-history-of-donald-knuth-part-1.md) [185:01].

> **Synthesis Note:** The six axioms form a chain. Axiom 1 gives the exponent test, Axiom 2 says the exponent belongs to the domain, Axiom 3 says fast rates are stages, Axiom 4 says stages are replaced, Axiom 5 says replacement is bounded by physical density, and Axiom 6 says the gain you count must be the total, not the unit. No single card states this chain.

## Genuine Tensions, Regime Boundaries & Broken Binaries

**Tension 1. Do exponentials end, or do they cascade?**
Wilson says exponential growth is a feature of a primitive technology and expects software to trail off into a logistic curve eventually [Autonomous Testing and the Future of Software Development - Will Wilson](../01_talks/dbc4c7e521_autonomous-testing-and-the-future-of-software-development-wi.md) [02:26].
Keller says the total return curve of computing is accelerating because it is a cascade, and that people who see a plateau are standing on one curve [Jim Keller: Moore’s Law is Not Dead](../01_talks/15fc271324_jim-keller-moores-law-is-not-dead.md) [13:14].
West sides with the bending view for companies, which scale sublinearly and eventually die [Geoffrey West on COMPLEXITY](../01_talks/0cd6d23b58_geoffrey-west-on-complexity.md) [37:46], and with the cascade view for societies, where each reset is needed and each cycle is shorter [Geoffrey West on COMPLEXITY](../01_talks/0cd6d23b58_geoffrey-west-on-complexity.md) [36:10].
The cards do not settle which view holds for software. Not established by these sources.

**Tension 2. Is Moore's law the model or the exception?**
Smil says nothing in the real world moves like Moore's law, and that the doubling applies only to electronics [Václav Smil at Driva Climate Investment Meeting 2019](../01_talks/042978b843_vaclav-smil-at-driva-climate-investment-meeting-2019.md) [20:47].
Keller says one visible limit does not end the law, and that a million x power gain came in 20 years [Jim Keller: Moore’s Law is Not Dead](../01_talks/15fc271324_jim-keller-moores-law-is-not-dead.md) [17:52].
These two statements are compatible. Smil limits the domain, Keller defends the domain. The disagreement is only about whether anyone may carry the electronics rate into energy.

**Tension 3. Is the fast energy transition possible?**
Smil says the fossil share moved from 91 to 89 percent in two decades [Václav Smil at Driva Climate Investment Meeting 2019](../01_talks/042978b843_vaclav-smil-at-driva-climate-investment-meeting-2019.md) [06:57].
A voice from the floor argues change is faster than that, and Smil concedes speed where a drop-in swap exists, such as a gas turbine for a coal-fired steam turbine [Václav Smil at Driva Climate Investment Meeting 2019](../01_talks/042978b843_vaclav-smil-at-driva-climate-investment-meeting-2019.md) [48:33] [Václav Smil at Driva Climate Investment Meeting 2019](../01_talks/042978b843_vaclav-smil-at-driva-climate-investment-meeting-2019.md) [49:18].
The disagreement on pace stays open in the card.

**Tension 4. Wait for hardware, or find the idea?**
Armstrong says the one way to make a program a million times faster is to do nothing and wait twenty years [Computer Science - A Guide for the Perplexed • Joe Armstrong • GOTO 2018](../01_talks/0e9de94b69_computer-science-a-guide-for-the-perplexed-joe-armstrong-got.md) [28:55].
Knuth says one good combinatorial idea can give the same million x [Oral History of Donald Knuth Part 1](../01_talks/7d767c7a79_oral-history-of-donald-knuth-part-1.md) [185:01], and he shows a one-symbol change giving a 50 times speedup [Oral History of Donald Knuth Part 1](../01_talks/7d767c7a79_oral-history-of-donald-knuth-part-1.md) [171:08].
Keller adds that processor performance is sublinear in transistors because of unpredictability [Jim Keller: Moore’s Law is Not Dead](../01_talks/15fc271324_jim-keller-moores-law-is-not-dead.md) [29:33], and that a 10x architectural gain makes a 2x process gain irrelevant [Jim Keller: Moore’s Law is Not Dead](../01_talks/15fc271324_jim-keller-moores-law-is-not-dead.md) [57:23].

**Regime boundaries**

- **Complicated** (Smil, Dahl): the system can be analysed with numbers. Power density arithmetic and process-versus-connection memory arithmetic work here. They fail when the system adds behaviour, such as the rebound in air travel [Václav Smil at Driva Climate Investment Meeting 2019](../01_talks/042978b843_vaclav-smil-at-driva-climate-investment-meeting-2019.md) [36:15].
- **Complex** (West, Keller, Wilson, Knuth): only coarse-grained averages hold. West says the framework predicts averages and not one individual [Geoffrey West on COMPLEXITY](../01_talks/0cd6d23b58_geoffrey-west-on-complexity.md) [29:09]. Keller says the belief of the team decides whether it prepares for the next wave [Jim Keller: Moore’s Law is Not Dead](../01_talks/15fc271324_jim-keller-moores-law-is-not-dead.md) [04:44].
- **Multi-regime** (Armstrong): the card header gives this label for both Armstrong talks, and the extractor marks it as an inference.
- **Clear and Chaotic:** Not established by these sources.

**Broken binaries**

- **Hardware versus algorithm.** The cards rank the levers but never show that you must pick one.
  > **Synthesis Note:** The levers act on different factors. Waiting for hardware multiplies throughput, and a new idea changes the cost class. Do both: wait for hardware on the throughput term, and use the idea on the term that hardware does not touch, such as the latency that Keller says grew from one clock to hundreds [Jim Keller: Moore’s Law is Not Dead](../01_talks/15fc271324_jim-keller-moores-law-is-not-dead.md) [32:42].
- **Fast server versus fault isolation.** Dahl says a child process per request costs 43 milliseconds, too heavy for a server that answers in under a millisecond [Ryan Dahl - History of Node.js](../01_talks/34e720c7f6_ryan-dahl-history-of-node-js.md) [47:21], while one uncaught exception kills every connection in the process [Ryan Dahl - History of Node.js](../01_talks/34e720c7f6_ryan-dahl-history-of-node-js.md) [36:30].
  > **Synthesis Note:** Domains remove the binary. Dahl says a domain groups a connection with its timers and calls and can be torn down together [Ryan Dahl - History of Node.js](../01_talks/34e720c7f6_ryan-dahl-history-of-node-js.md) [38:01]. The card also says domains are a new idea with unclear results, so this is a direction and not a proven fix.

## Worked Example + Counterexample

**Worked example. A 20-year capacity plan for two components.**
A planner must size a system for 20 years and has two components. One is electronics-like and one is energy-like.

1. **Pick the exponent by domain (Axiom 2).** Smil gives 1.5 to 3 percent a year for energy and materials [Václav Smil at Driva Climate Investment Meeting 2019](../01_talks/042978b843_vaclav-smil-at-driva-climate-investment-meeting-2019.md) [20:47]. Over 20 years, compounding gives roughly 1.35 to 1.81 times. The electronics rate Smil quotes is a doubling every 2 years, which is 10 doublings in 20 years, or 1,024 times.
2. **Check the stated hardware rate (Axiom 6).** Armstrong says a factor of a thousand every ten years, so a million in twenty [Computer Science - A Guide for the Perplexed • Joe Armstrong • GOTO 2018](../01_talks/0e9de94b69_computer-science-a-guide-for-the-perplexed-joe-armstrong-got.md) [27:22].
3. **Test the density (Axiom 5).** For the energy-like component, ask for the density gap before the improvement rate. Smil's ship case is four orders of magnitude [Václav Smil at Driva Climate Investment Meeting 2019](../01_talks/042978b843_vaclav-smil-at-driva-climate-investment-meeting-2019.md) [26:10], far beyond any 1.5 to 3 percent a year path.
4. **Count the volume (Axiom 6).** If demand grows, the per-unit gain is not the plan. The airline numbers show a 70 percent unit gain swamped by a rise from 0.2 to 6 trillion passenger kilometres [Václav Smil at Driva Climate Investment Meeting 2019](../01_talks/042978b843_vaclav-smil-at-driva-climate-investment-meeting-2019.md) [36:15].
5. **Plan the reset (Axioms 1 and 4).** If the demand loop has an exponent above one, West says the plan needs a named innovation before resources run short [Geoffrey West on COMPLEXITY](../01_talks/0cd6d23b58_geoffrey-west-on-complexity.md) [32:15].

> **Synthesis Note:** The compounded values 1.35, 1.81 and 1,024 are my own arithmetic on the card rates, and they do not match. Armstrong's thousand per ten years and Smil's doubling every 2 years (32 per ten years) differ by a factor of about 30 per decade. The cards do not say why. One possible reading is that Armstrong counts whole-machine speed and Smil counts components on a chip, but that reading is mine. Not established by these sources.

**Counterexample. "Just wait for hardware" on a system that does not use the hardware.**
Armstrong's rule says the big gain is to wait [Joe Armstrong - Keynote: The Forgotten Ideas in Computer Science - Code BEAM SF 2018](../01_talks/13e23c7caf_joe-armstrong-keynote-the-forgotten-ideas-in-computer-scienc.md) [30:40].
It fails in two places that the cards show.

- **A lock sets the ceiling.** In Dahl's account Rails held a lock per request, and removing that lock bought nothing because Ruby ran one thing at a time under its own lock [Ryan Dahl - History of Node.js](../01_talks/34e720c7f6_ryan-dahl-history-of-node-js.md) [10:54]. More hardware adds more cores that the interpreter cannot use. A line moved from Ruby to C made the server about 5% faster [Ryan Dahl - History of Node.js](../01_talks/34e720c7f6_ryan-dahl-history-of-node-js.md) [17:53].
- **A latency, not a throughput, sets the ceiling.** Transistors per core rose 1000x while IPC rose only 10x [Jim Keller: Moore’s Law is Not Dead](../01_talks/15fc271324_jim-keller-moores-law-is-not-dead.md) [06:17], and memory latency went from one clock to hundreds [Jim Keller: Moore’s Law is Not Dead](../01_talks/15fc271324_jim-keller-moores-law-is-not-dead.md) [32:42].

> **Synthesis Note:** The reasoning fails when the limiting term is a serial resource, such as a lock or a memory round trip. A hardware gain multiplies the parallel and capacity terms, and leaves the serial term unchanged. Armstrong's own card says the talk gives no condition under which waiting stops working [Joe Armstrong - Keynote: The Forgotten Ideas in Computer Science - Code BEAM SF 2018](../01_talks/13e23c7caf_joe-armstrong-keynote-the-forgotten-ideas-in-computer-scienc.md) [31:25], so this boundary comes from Dahl and Keller, not from Armstrong.

## Prediction & Applied Drills

**D1 (prediction).** A city doubles in population. Using the exponents West reports for city infrastructure and for socioeconomic output, predict by what factor road length and wages change, and whether per person values go up or down. Write your prediction before you compute it.

**D2 (prediction).** A team plans a 20 year roadmap and assumes its energy-storage component will improve at the same yearly rate as chips. Smil says energy and materials improve at 1.5 to 3 percent a year. Predict how large the gap between plan and outcome grows, and name which input in the plan carries the error.

**D3 (prediction).** A chat server holds 10,000 simultaneous connections. Design A runs one process per connection. Design B runs one thread that handles all connections. Using the per process and per connection costs from Dahl, predict the memory floor of each design. Then predict what happens to the users when the code throws one uncaught exception in each design.

**D4 (applied).** Pick a real service you run. List the yearly improvement of each major part, such as compute, memory latency, network and storage. Find the part that has scaled least, using Keller's comparison of transistor count and memory latency as the model. Redesign one layer so the extra resource hides that part, and state what you would measure to check the redesign.

**D5 (prediction).** Smil reports that a 787 uses about 70 percent less energy per passenger kilometre than the first jet, while air travel grew from about 0.2 trillion to about 6 trillion passenger kilometres. Predict whether total energy for flying rose or fell, and by roughly what factor. Then say which of your own systems has the same shape.

**D6 (applied).** Take one metric of your own system that has grown for two years, such as data volume or request count. Plot it on a log log scale against system size and read the exponent. Decide whether it is an early exponential in Wilson's sense, a sublinear curve that bends like West's companies, or a cascade of curves like Keller's. State which reset event you would plan before the next limit.

**D7 (applied).** Choose a slow batch job in a real pipeline. Estimate the gain of each lever from Armstrong's ranking: algorithm, language, hardware wait. Then name the one change of idea that Knuth's case suggests, and the serial term that hardware would not change. Decide which lever you would use first and why.
