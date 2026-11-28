# Tier 1 digest (43 talks)

## 042978b843 | Václav Smil at Driva Climate Investment Meeting 2019
Václav Smil | 52:11 | schema A | regime Complicated | visual low
Thesis: The world has burned more carbon, not less, since 1992, and a transition that must replace fossil feedstocks in steel, cement, ammonia and plastics and shrink power density cannot be fast or cheap by 2030 or 2050, so the only short-term lever is to consume much less. [43:09]
- X: We are moving away from fossil fuels, and the move is accelerating. -> Fossil fuels gave 91 percent of world primary energy in 1990 and 89 percent in 2019. CO2 from fossil combustion is nearly 60 percent higher than in 1992.
- X: Energy technology improves like electronics, so the transition can be fast. -> The doubling of components on a microchip every 2 years applies only to electronics. Steam turbine efficiency, light, steel and crop yields improve by about 1.5 to 3 p...
- X: Installing a lot of renewable capacity decarbonizes a grid. -> Capacity is not electricity. A source with a low load factor needs a second system on standby.
- X: Electric vehicles and batteries will carry transport, including shipping. -> A battery stores far less energy per kilogram than diesel, and the gap compounds with power and range.
- X: Efficiency gains will cut total energy use. -> Per-unit gains were swamped by growth in volume.

## 0cd6d23b58 | Geoffrey West on COMPLEXITY
Geoffrey West | 40:51 | schema A | regime Complex | visual low
Thesis: Living systems and cities are sustained by networks, and a single growth equation whose exponent beta sits below or above one decides whether growth levels off for billions of years or runs into a finite time singularity that forces ever faster innovation and an ever faster socioeconomic clock. [31:29]
- X: Living systems are too diverse and historically contingent for simple laws. -> Metabolic rate against body mass is a straight line on a log log plot, with a slope close to 3/4, from molecules to whales.
- X: Double the size and you need double the energy. -> The slope is below one, so there is a systematic economy of scale.
- X: One year means the same to every creature. -> Lifespan and heart rate cancel, so heartbeats per lifetime are about constant, and experienced time differs.
- X: Cities are as varied as their histories, so size says little. -> Infrastructure scales sublinearly and socioeconomic output scales superlinearly, with the same exponents across countries.
- X: Continuous growth is simply good for an economy. -> With beta above one, growth is super exponential but hits a finite time singularity and collapses unless a major innovation resets it.

## 0e9de94b69 | Computer Science - A Guide for the Perplexed • Joe Armstrong • GOTO 2018
Joe Armstrong | 1:02:28 | schema A | regime Multi-regime | visual low
Thesis: Software has outgrown what any person can understand, so you must cut the field down to a few old, small, understandable things, because bad code and unexamined complexity grow while physics, people and money set the limits [07:19].
- X: A good teacher gives a long reading list. -> A long list is not read. A short list forces the author to take responsibility and decide what matters most.
- X: To make a program faster, write a smarter algorithm or pick a faster language. -> A better algorithm gives maybe six times. A language change gives more. The big gain is waiting for hardware.
- X: Computer science studies the problems that people have. -> The topics of research and the problems of the neighbours do not meet, and the industry solves the problem of making money.
- X: Version numbers such as HTTP 1.1 identify software well enough. -> A version number is not precise enough to guarantee that a client and server work together. A checksum of the code is.
- X: Small UI improvements are worth the effort for users. -> The cost to learn a change is so long that users reject it.

## 13e23c7caf | Joe Armstrong - Keynote: The Forgotten Ideas in Computer Science - Code BEAM SF 2018
Joe Armstrong | 49:36 | schema A | regime Multi-regime | visual low
Thesis: Progress in software is slow, and the ideas that matter most (small systems one person can understand, text flowing between programs, links that cannot break) were buried under bloat, lock-in and distraction, so the next generation should rebuild them at the edge.
- X: Computer science advances quickly. -> Progress is very slow. Fashionable novelty hides this.
- X: A big system needs an army of designers, and understanding can be split up. -> If no single person understands the whole system, it should probably not be built. Hard tasks do not partition.
- X: Tune the code to make it fast. -> Hardware does most of the speedup, so wait for it.
- X: Applications and GUIs are progress. -> They lock users in and break the pipe, where one program output is the next program input.
- X: The web is a good model of linked knowledge. -> Links are one-way, so a moved or deleted page breaks every page that points to it. A wiki keeps links inside one space.

## 15fc271324 | Jim Keller: Moore’s Law is Not Dead
Jim Keller (introduced by Tsu-Jae King Liu, hosted by Eric Paulos) | 1:04:53 | schema A | regime Complex | visual low
Thesis: Moore's Law is a cascade of many different diminishing-return curves, so each visible limit gets replaced by a new kind of innovation, and the real constraint is whether teams believe the scaling will continue and prepare for it [13:14].
- X: One visible limit means the whole law is ending. -> An accelerating return curve is made of a cascade of diminishing return curves, and the next wave is often a very different thing. People standing on the current curve...
- X: The wavelength of light stops printing smaller features. -> The limit was worked around by correcting the pattern on the mask, which the speaker says gave something like 20 to 50x. EUV later reset the wavelength.
- X: Power scaling is a hard wall. -> A million x improvement in power was achieved in 20 years.
- X: Wafers will become too expensive, so cost per transistor will cross over. -> Fabs always promise the crossover soon, and the speaker says it has never happened because high-volume manufacturing radically improves the how.
- X: Modern programmers are just inefficient, so abstraction layers are waste. -> Abstraction layers are how a small amount of human effort reaches a very large computation.

## 1a05fb1313 | Republic, Lost | Lawrence Lessig | Talks at Google
Lawrence Lessig | 57:19 | schema A | regime Complex | visual low
Thesis: Congress has grown dependent on funders instead of on the people alone, this legal "dependence corruption" bends tax, regulation and agenda toward fundraising, and only small-dollar public funding, pushed by citizen root strikers through an outside route such as a convention, can restore the dependence the framers intended. [19:10]
- X: Congress answers to the people, and the only worry is individual bad actors. -> Congress answers to a second dependence, the funders, who are not the people. The system is bent even when no one breaks a law.
- X: Corruption means brown paper bags and illegal cash. -> Corruption means the wrong dependence sits in the middle of a lawful system.
- X: Policy is chosen on its merits, and a test that passes becomes permanent. -> Policy is shaped to make fundraising easy. A temporary rule creates a repeating reason for donors to pay.
- X: A law passed on this problem would fix it, since Congress can change any law. -> Members who hope to become lobbyists will not change the system that carries them there, so the ordinary statute path is closed.
- X: The failure is the work of evil people, so removing them fixes it. -> The failure is the passivity of decent people who could have picked up a phone.

## 1f0cdbfa8e | "Testing Distributed Systems w/ Deterministic Simulation" by Will Wilson
Will Wilson | 40:20 | schema A | regime Complex | visual low
Thesis: Distributed systems are hard to debug because their execution history is not a pure function of their inputs, so you fix that by simulating the whole system in one deterministic process where the simulator itself injects all the randomness and faults on purpose.
- X: Distributed bugs are hard because the systems are complicated. -> Complexity is granted, but the real cause is missing repeatability: the history is not a pure function of the inputs.
- X: You build the database first and test it afterwards. -> Build a totally deterministic simulation of the database first, then add real disk and network talking on top.
- X: Randomness in tests is something to remove. -> Randomness must be present, but only the kind the simulator puts there on purpose, driven by a seeded generator.
- X: Customers and production are the best bug finders. -> The lab must find more bugs per CPU hour than customers do, by many orders of magnitude, so it raises fault rates and speeds up time.
- X: Hardware failures are independent random events. -> Failures are correlated, so a Gaussian model hides cascades that simulation can produce on demand.

## 23e7306d8f | Social Physics: How Good Ideas Spread | Sandy Pentland | Talks at Google
Sandy Pentland (introduced by Bradley Horowitz) | 54:47 | schema A | regime Complex | visual low
Thesis: Behavior change comes from reinforcement among peers with strong ties, not from individual incentives or broadcast information, so the lever is the pattern of links between people, which can be measured and changed [13:10].
- X: People are rational individuals, so pay the individual to change. -> About half of the variance in what people choose comes from peer exposure. An incentive that fights the social pressure fails, and it stops working when the money stops.
- X: More information changes behavior. -> Information changes what you know. Behavior changes when several strong-tie peers try the same idea.
- X: A bigger network of broadcast invitations is more persuasive. -> Who sends it matters more than how many send it.
- X: More social learning always gives better decisions. -> Returns rise with diversity of new strategies and then fall once the loops close.
- X: A fix for a group needs a fix for each person. -> Fixing the loop structure fixes the ensemble.

## 24d403c263 | CppCon 2019: Matt Godbolt “Compiler Explorer: Behind The Scenes”
Matt Godbolt | 1:00:21 | schema A | regime Multi-regime | visual low
Thesis: A two-second shell loop that showed compiler output grew into a public service of 400 plus compilers run by volunteers, and its worst outages came from hidden state and missing monitoring in cheap infrastructure, not from the compilers. [37:58]
- X: A compiler is the slowest thing in the world, so you cannot experiment with small code. -> A compiler is fast on a small snippet. Speed only drops when you add something like boost.
- X: Copy every compiler to every machine, or use small services like Amazon lambda. -> More than 250 gigabytes of compiler binaries cannot be shipped to a new instance quickly, so the compilers sit on one shared network drive.
- X: A configuration change that you reload and see working is a safe change. -> An edge cache takes a long time to propagate, so the check passes on the edge nearest you while the rest of the world is broken.
- X: If the system is up, the resource limits behind it are fine. -> A resource can drain silently when nobody monitors it.
- X: A compiler is a harmless tool, so only the code that runs needs a sandbox. -> The compiler itself is an attack vector.

## 2d3534379e | Velocity 2012: Richard Cook, "How Complex Systems Fail"
Richard Cook | 28:21 | schema A | regime Complex | visual low
Thesis: Systems stay up because operators continuously monitor, respond, adapt and learn in the messy system as found, not because the system as imagined was designed reliable, so designers must expose controls, internals and maintenance to operators to engineer that resilience ahead of time.
- X: The surprising thing about complex systems is that they fail so often. -> The surprise is that accidents are so few. Given how systems are designed, run and maintained, there should be crashes all the time.
- X: A system is what its state diagrams, rack layouts and fault trees say it is. -> Those are the system as imagined: static and deterministic. The system as found is dynamic, stochastic, and always under maintenance.
- X: A reasonable feature plus reasonable setup gives a safe system. -> Reasonable parts can combine into a hidden time bomb that only fires after a long delay.
- X: Reliability built at design time (layers, redundancy, formal review) is what we want. -> What we want is resilience: withstanding transients, recovering fast, and handling situations never considered at design time.
- X: Protect the system from people by hiding controls and abstracting details. -> At 3:00 in the morning only operators can help, so controls, lift points and internals must be exposed and operators trusted.

## 34e720c7f6 | Ryan Dahl - History of Node.js
Ryan Dahl | 1:03:41 | schema B | regime Complicated | visual low
Thesis: Node came from seeing a web server as a way to answer requests, not a directory of files, then putting all I/O on one non-blocking thread in JavaScript, the one language with no blocking libraries to spoil the model.
- X: A web server is a directory of files that Apache maps by file extension. -> A web server is a way to respond to requests. Serving a file is a separate job that reads the disk and sends the bytes.
- X: Rails is slow because of bad code, so better Rails code or a rewrite like Merb fixes it. -> The limit sits deeper: a lock around every request, and under that a lock inside the Ruby interpreter. Removing the top lock bought nothing.
- X: A language that is nicer to write, such as Ruby, is worth a little speed. -> Each line of Ruby moved into C made the server about 5% faster, so the language was the bottleneck.
- X: A young, bare language is a weakness for server work. -> Having no file, socket or server libraries was the advantage, because one blocking call breaks a non-blocking system.
- X: Fault tolerance is cheap: start a child process per request. -> A node process costs tens of milliseconds and megabytes, while a connection costs about one kilobyte.

## 3b33f5bdfa | "I See What You Mean" by Peter Alvaro
Peter Alvaro | 52:29 | schema A | regime Complicated | visual low
Thesis: If a distributed program is written in a logic language where time is explicit and negation is absent or tightly controlled, its many possible executions collapse into one unique meaning, so outcomes are deterministic without coordination.
- X: To trust a distributed program you must reason about every behavior it can have. -> You can reason about outcomes instead. If the operations have the right algebraic properties, all behaviors collapse into one.
- X: Mutable state is the enemy of logical reasoning. -> State is induction in time. It is the thing that lets two ephemeral facts meet at the same place and time.
- X: Abstraction is a wall that separates library writers from users. -> Abstraction should stay fluid. Hide the representation of state and control flow, but let people look below the facade.
- X: Program meaning is what the program does to a machine. -> Meaning can be the data that makes the program true. In Datalog that data is the minimal model.
- X: More expressive languages are always better for distributed systems. -> A language that is too big does not help. The useful fragment drops negation and is still confluent.

## 3b92fecad4 | Cybersecurity as Realpolitik by Dan Geer presented at Black Hat USA 2014
Dan Geer | 54:35 | schema A | regime Complex | visual low
Thesis: Cyberspace power now outgrows institutions' ability to steer it, so policy must bound dependence, make fallbacks and liability real, and choose the least worse option, because the root cause of risk is dependence on expectations of system state.
- X: Being taken seriously means cybersecurity gets handled well. -> Being taken seriously is not the same as being taken usefully, coherently or lastingly. Policy now outruns any single person's grasp of the field.
- X: Defenders will learn of their own breaches. -> The victim often does not discover the breach. Third parties do, so silence by finders means the victim may never know.
- X: Software liability would be impossible or would end computing. -> Product liability is old and general. Only religion and software escape it, and a strawman rule can let a vendor escape liability by shipping source.
- X: Finding and fixing more vulnerabilities always helps. -> It helps only if vulnerabilities are sparse. If they are dense, finding them is wasted money and security theater.
- X: A bigger and more connected system is a more capable one. -> Each added dependency adds surprise. The financial industry itself admitted it cannot manage its dependencies.

## 3cbdd23dbf | Office Hours at Startup School 2013 with Paul Graham and Sam Altman
Paul Graham and Sam Altman (interviewers), with founders from a coding game, give00.com and Flexport | 29:08 | schema A | regime Complex | visual low
Thesis: In a few minutes of questioning, the interviewers test each founder's claims against real numbers, real users and real stories, and tell founders to stay empirical and not wire in an outcome too early.
- X: A launch is the end of preparation, and success is a good problem. -> Success without capacity looks like failure. Users saw 404 errors, and the team had to restart the server by hand.
- X: The builder knows what a beginner finds easy. -> A builder with some technical background assumed knowledge that the real users did not have.
- X: A recruiter saying yes means the business model is proven. -> Recruiter talk is cheap. The model is only validated by placements.
- X: A big market number makes a pitch stronger. -> A number that is too big makes investors stop believing the pitch.
- X: Pick the best use case early and build for it. -> The use case should grow on its own. Wiring in an outcome too early can bind the product to the wrong one.

## 4621c57359 | Simplicity Ain't Easy - Stuart Halloway
Stuart Halloway | 50:01 | schema A | regime Complicated | visual low
Thesis: Simple means not compound. It is an objective, fundamental definition that differs from easy, few, minimal or familiar, and designing from simples, delivered a la carte and composed through data, is the way the speaker recommends building software.
- X: Simple means a small count: fewer lines, fewer tools, fewer arrows. -> Complexity comes from interactions and varieties of interactions, not from numbers.
- X: Simple means easy to learn, familiar or beginner friendly. -> Ease of getting started is a value, but it is a poor foundation for a career or a design.
- X: Simple is hopelessly subjective, so one man's simple is another man's complex. -> Simple has an objective definition, and the definition informs designs.
- X: Objects are the standard way to get polymorphism, namespaces and reuse, so you take the whole package. -> The same features can be delivered separately, which avoids the snowball of compounds in libraries.
- X: A reflection API should solve the complete problem, with filtering and printing built in. -> Reflection, filtering and printing are three separate pieces that compose through generic wiring.

## 489611caf8 | Joe Armstrong & Alan Kay - Joe Armstrong interviews Alan Kay
Joe Armstrong, Alan Kay | 1:16:55 | schema B | regime Complex | visual low
Thesis: Computing is a pop culture that ignores its past; systems that must scale to internet size need independent protected objects exchanging messages, meaning over data, and state advanced through labeled situations, thinking like biology and physics rather than like gears.
- X: An object is mostly a data structure with methods attached. -> Kay says you cannot go lower than a whole computer, so the unit of design is a protected computer-like entity in process, and going to data structures or procedures is...
- X: Programs scale by meshing procedure calls tightly, like gears. -> At internet scale you have to move to messaging. Armstrong adds that CSP was too rigid, too gear-like and not enough biology-like.
- X: Changing state over time needs monads or other logical contortions. -> McCarthy labeled every fact with the situation it was valid in, so going from situation three to situation four is purely functional, like tail recursion with a simult...
- X: The internet is finished once TCP/IP works. -> Kay says the team only did TCP/IP and not the consistent objects across the internet that the network needed, and then almost nothing more was done.
- X: The big problem to solve is big data. -> Kay says the problem is big meaning, because people turn sub-problems into the problem.

## 49f2e3018d | "Systems that run forever self-heal and scale" by Joe Armstrong (2013)
Joe Armstrong | 1:10:23 | schema A | regime Complex | visual low
Thesis: Fault tolerance needs isolated, concurrent processes on at least two machines that share nothing and detect failures, so other processes repair them remotely; scalability, testability and live upgrade then come free, and crashing beats defensive error handling.
- X: Replication is easy: keep an odd number of copies, send in parallel, let the majority win. -> The vote hides the case where the minority did not agree. With only two replicas, the survivor cannot say if its value is current.
- X: If a proof says the algorithm is correct, the code is correct. -> A proof is only as good as its simplifying assumptions.
- X: Make a program fast first, then make it right. Use shared or lazy data to be efficient. -> Fault tolerance forbids shared or lazy data across machines. You copy everything, because a crash would lose half of a split data structure.
- X: A fault tolerant system can run on one machine. -> One machine is one failure. You need at least two computers, so you must do distributed programming.
- X: Design for 10 users and scale up. -> A design for a huge number scaled down is a different architecture. It is less efficient at 10,000 but you know it will scale.

## 4e69550e17 | Stuart Halloway - Narcissistic Design
Stuart Halloway | 37:15 | schema A | regime Complex | visual low
Thesis: Delivered as satire: each common habit (setters, APIs over data, DSLs, static typing across boundaries, update in place, leaning on context) pushes complexity onto neighbours, and the talk shows how to read each habit as a way to make everyone else depend on you.
- X: Setters are harmless and everyone agrees on them. -> A constructor ends in a moment where the object is valid. A setter removes that guarantee, and it breaks the interface the object implements. Composed setable objects...
- X: An API is a better offer to users than raw data. -> Data is decoupled in time and in language, and it is effectively immutable once made. An API couples the caller to a running program and a language.
- X: Strict static typing across subsystems makes the system rigorous. -> Types specified so exactly that every intermediary must know them make every intermediary a failure point. The web scaled while dynamically typed.
- X: Update in place is the natural design for software. -> It suits a world of expensive memory, slow storage and precious machines. It makes sharing, distribution, concurrency and caching hard.
- X: An ORM or a build tool is a convenience for developers. -> Both stack setters, API over data, DSL over API, always connected, new abstractions for information, update in place and leaning on context.

## 5a60393fdf | Hillel Wayne - Beyond Unit Tests: Taking Your Testing to the Next Level - PyCon 2018
Hillel Wayne | 29:21 | schema A | regime Complicated | visual low
Thesis: Hand-written example tests cover only the inputs you think of. Generate inputs with property tests, put assertions called contracts inside the code, and combine both so that failures in a whole system point to the module that caused them.
- X: A good set of unit tests makes a function safe. -> Hand-written tests cover a few points of the input space. Whole regions and their edge cases stay untested.
- X: Code that passes its unit tests and looks defensive is correct. -> A property can expose a bug that a human review and a good-looking test list both miss.
- X: Static types will localize and solve bugs. -> Types localize a bug to a function boundary, but they cannot express behavior.
- X: Integration tests are too hard, so write few of them. -> Contracts give every module boundary an invariant, so a failing high-level test names a likely culprit.
- X: Randomized tests cannot catch regressions. -> The library stores every failure it finds and replays it in later runs.

## 605919292f | A Conversation with Stewart Brand (Devcon4)
Stewart Brand (interviewed on stage, with panelists Wendell Davis and Althea Allen as heard in the captions) | 50:34 | schema B | regime Complex | visual low
Thesis: Durable change comes from tools that give people agency and that locals adapt to their own situation, not from fixing human nature or designing against imagined problems; engage the valuable institutions, answer real problems early, and keep moving.
- X: To fix the world, get people to behave better. -> Human nature is very difficult to move. Tools are easy to move, easy to invent and easier to deploy when they work.
- X: Hackers built the personal computer. -> Hackers are the glory part, not the main part. Most real engineering came from narrow-tie workers on federal or corporate money.
- X: Rich countries must fix the digital divide for the poor. -> Rich buyers pay to push a tool down the learning curve until it works. Then the poor adopt it on their own terms.
- X: A careful designer anticipates every problem up front. -> Over-anticipation designs freedom out of the system. Wait for the real problem and hunt for it early.
- X: Anonymity is good for open discourse. -> Anonymity is far better in theory than in practice. Responsibility needs a creature behind the words.

## 63b9fd99c3 | Elm Europe 2017 - Richard Feldman - Scaling Elm Apps
Richard Feldman | 59:51 | schema A | regime Complicated | visual low
Thesis: An Elm app scales by building, discovering patterns, and refactoring, and the key tactic is narrowing function types so less must be held in your head, using the simplest API and a single source of truth instead of object-style communication.
- X: Splitting a big view into helper functions makes the code easier to hold in your head. -> Helpers with the same arguments as the original only organize. Narrowing what each function accepts is what shrinks what you must remember.
- X: Grouping model fields with comments or nested records reduces complexity. -> Comments leave the field count unchanged. Nested records add fields and nested updates. Extensible records give the narrow function without changing the data model.
- X: Duplicated logic in update is best removed by calling update again. -> A recursive call couples two branches, so a later change to one silently changes the other. A helper function shares code without coupling.
- X: Scaling a UI means reusable objects that hold local state and talk to parents. -> Elm has no objects, so one source of truth in the model is simpler and makes some bugs impossible to represent.
- X: An update function must have the exact type that the program expects. -> Update is only a function. It can return extra values, and only the top level must match the expected shape.

## 71569fa687 | "Transactions: myths, surprises and opportunities" by Martin Kleppmann
Martin Kleppmann | 41:08 | schema A | regime Multi-regime | visual low
Thesis: The ACID letters and the isolation level names describe 1970s implementation details, not clear guarantees. Single-database serializability is achievable by three techniques, but across services it needs consensus, so open work remains on causality without coordination.
- X: ACID is a precise, shared contract, and the C is the C of the CAP theorem. -> The letters are closer to a memory aid than a definition. The C is a property of how the application uses the database, not of the database.
- X: If a database offers repeatable read or even something labelled serializable, race conditions are handled. -> Isolation level names come from lock settings in one 1970s system. Only about half of the surveyed databases offer serializable, and it is the default in about three o...
- X: Two transactions that write to different places cannot conflict, so a plain lock is enough. -> Each transaction can read, decide, then write to a different place. The premise of the decision may be false by commit time.
- X: Serializability needs heavy locking, so weak isolation is the only practical choice. -> Serial execution and serializable snapshot isolation give serializability without long blocking locks, each with a price.
- X: Microservices that each own a database can still get transactions by adding a coordinator. -> Cross-service serializability is an atomic broadcast problem, equivalent to consensus. It couples failure domains.

## 779662ec38 | Alto System Project: Dan Ingalls demonstrates Smalltalk
Dan Ingalls (interviewers not named in the transcript) | 2:08:02 | schema C | regime Multi-regime | visual high
Thesis: A message-sending language whose every part, including classes and stack frames, is a first-class object lets the system be compiled, debugged and changed while it runs, and that liveness, with a turnaround of a second or two, drives creativity and leverage.
- X: A friendly message syntax costs nothing at run time. -> In Smalltalk 72 the programs parsed themselves as they ran, and a token's meaning was unknown until you read what the computer would do. That made the language slow an...
- X: A debugger needs special low-level code. -> If a stack frame is an ordinary object, the debugger is ordinary Smalltalk code that can inspect a suspended process.
- X: A machine with 64 K words cannot hold a rich system. -> A hashed object table keeps only the working set in memory, so the address space is larger than the physical memory.
- X: Graphics primitives must be hand-written assembly. -> One bit blit primitive carries the hard work, and the line drawing algorithm above it is editable source code.
- X: A change that pleases a visitor needs a redesign. -> A general numeric method may already accept a different number type.

## 78d2514fad | Brian Goetz - Stewardship: the Sobering Parts
Brian Goetz | 1:03:31 | schema A | regime Complex | visual low
Thesis: A steward of a platform with billions of lines of deployed code treats compatibility as the asset, so changes are few and large, and when the right answer is unknown the correct move is to do nothing rather than the wrong thing.
- X: Lambdas obviously need a function type, because every typed language with lambdas has one. -> The obvious answer was wrong. The JVM has no native function type, so adding one means new signatures, new bytecodes and new verification rules, or erased boxed types.
- X: A small, obviously good fix is cheap to make. -> With millions of users there is no minor change and nothing is obvious. Even implicit int to Integer conversion made old call sites ambiguous.
- X: Breaking compatibility once, for the users' own good, is a pragmatic trade. -> The value of the platform is a collective discipline of not breaking. One exception invites more, and trust can only be broken once.
- X: Objects are cheap abstraction because the VM optimizes away what it can. -> The VM optimizes code abstraction well but not data abstraction. Every object pays for identity even when it needs neither mutability nor polymorphism.

## 7d767c7a79 | Oral History of Donald Knuth Part 1
Donald Knuth (interviewee) and Edward Feigenbaum (interviewer) | 3:07:26 | schema B | regime Complex | visual low
Thesis: Knuth's account of his career says that the valuable move is to find a fruitful problem, not just any problem, and that his best ideas came where hands-on programming met mathematics, at a personal cost he only understood when his body gave out in 1967.
- X: A very bright student can skip algebra because easy problems fall to intuition. -> The intuition covers only the easy cases. The student never learns the tool that the hard case needs.
- X: The hard part of research is solving the problem. -> The hard part is finding a problem that has juice, gives spin-offs and links to other things.
- X: Programming and mathematics are separate jobs. -> A programmer's daily task can contain a mathematical problem that opens a research field.
- X: Structured programming means removing go-to statements. -> A numerical goal does not change structure. People wrote programs as messy as before without the word go-to.
- X: "Combinatorial" means explosion, which is bad news. -> It means skill is needed. One good idea can remove six orders of magnitude of cost.

## 84a34b456f | "We Really Don't Know How to Compute!" - Gerald Sussman (2011)
Gerald Sussman | 1:04:19 | schema A | regime Complex | visual low
Thesis: The real problem for computer engineers is evolvability, not correctness, and flexible systems may need a new architecture: propagators whose cells monotonically accumulate information with its provenance, instead of rigid expression trees.
- X: Programmers must economize on operations and memory. -> Memory and computing are free in practice. Minimizing latency matters, and the real cost is programmer time.
- X: Correctness is the central problem, so prove everything before you write the program. -> Most things do not have to work perfectly. The problem is that code cannot be modified for uses the designer never intended.
- X: A program computes values and each cell or variable holds one answer. -> A cell can hold accumulating information about a value, and every new fact can tighten the others.
- X: When data conflicts, the system must be made consistent or it falls apart. -> A system can keep locally consistent world views and tolerate contradictions, as a mind does.
- X: A derivative needs symbolic algebra or a special tool. -> A generic extension of the primitive operations gives the chain rule automatically and numerically.

## 85425dbda8 | Evan Czaplicki - Let's be mainstream! User focused design in Elm - Curry On
Evan Czaplicki | 58:23 | schema A | regime Complex | visual low
Thesis: Typed functional languages stay small because they chase maintainability and ignore the usability and messaging that front-end JavaScript programmers need, so the way to win is to design for those programmers from day one: gradual learning, direct words, a welcoming culture, minimal features and tools that only the language's invariants make possible. [12:32]
- X: Typed functional languages are rare because the idea is not good enough or the world has not noticed. -> They arrived at each earlier transition and solved the stated concerns, but they "didn't connect and didn't make it big". The speaker's rough theory is self-destructiv...
- X: To fix adoption, make the ML-family languages easier to use. -> That moves a small set of users to a place they do not necessarily want to go. The goal is to get JavaScript to the maintainable and usable corner, which gives differe...
- X: A precise technical term is the best way to pitch a feature. -> Each term the reader must look up loses a share of readers. A term that maps to a daily JavaScript problem connects at once.
- X: Users must learn monads before they can use monadic code. -> They can use the pattern first and learn the general name later.
- X: A fancier feature set gives a better language. -> A minimal solution is often enough, and a simpler foundation gives simpler code in practice.

## 8dfcecdcdf | Conflict Resolution for Eventual Consistency • Martin Kleppmann • GOTO 2016
Martin Kleppmann | 51:36 | schema A | regime Complex | visual low
Thesis: Replicas that edit offline and sync asynchronously can converge without losing data if every element has a unique ID and merging is a deterministic function of IDs, but nested JSON merges still break schema expectations, and no one right merge exists.
- X: Put everything on one central server and serialize updates, and conflicts disappear. -> Serializing removes conflicts, but it costs offline use, adds a synchronous round trip per change, and creates a single point of failure.
- X: Last writer wins is an acceptable way to get eventual consistency. -> It picks a winner by timestamp and throws the other change away, so it breaks the no-data-loss requirement.
- X: An edit can be described by an index, like insert at position four. -> An index shifts when a concurrent insert lands earlier, so the message must be rewritten, which needs a transforming server.
- X: Deleting is the easy case. -> A deleted ID must stay forever as a tombstone, because later operations use IDs as pointers into the list.
- X: If each field is merged by the same sensible rule, the merged object is sensible. -> Per-field logic can yield an object that violates the implicit schema.

## 962bfd0385 | The Simple Essence of Automatic Differentiation - Conal Elliott
Conal Elliott (introduced by a host heard as "Daan" and later addressed as "Don") | 1:30:45 | schema B | regime Complicated | visual low
Thesis: A derivative is a linear map, so automatic differentiation reduces to one structure-preserving translation of identity, composition, projections and fork, and forward mode, reverse mode and backpropagation fall out as different representations of that linear map. [03:11]
- X: The derivative of a function at a point is a number, a vector, a covector or a matrix. -> The derivative is a linear transformation. Numbers and matrices are only representations of it.
- X: Automatic differentiation is all about the chain rule. -> The chain rule covers only sequential composition, and it is not compositional because the derivative of a composition also needs f itself. The fix is to return the va...
- X: Automatic differentiation, symbolic differentiation and numeric approximation are three different methods, and graphs are the n... -> Automatic differentiation is symbolic differentiation performed by a compiler, and differentiation is about functions, not graphs.
- X: Linear maps should be matrices, because everyone uses matrices. -> The matrix representation is called a bad idea. Function representation is cheap to build but costly to turn into data.
- X: Forward mode with dual numbers is a clean model. -> A function from dual numbers to dual numbers can make the value out depend on the derivative in, which is meaningless.

## 973696ba3c | Velocity NY 2013: Richard Cook, "Resilience In Complex Adaptive Systems"
Richard Cook | 19:10 | schema A | regime Complex | visual low
Thesis: Economic and workload pressure constantly push a system's operating point toward the accident boundary, and a margin that never fails gets eroded, so systems stay safe only because operators monitor, react, anticipate and learn, not because of rules or campaigns.
- X: Systems are safe because we write rules and run safety campaigns. -> Campaigns have almost no effect on the operating point. Safety comes from resilience, which is monitoring, reacting, anticipating and learning by operators.
- X: An accident teaches the organization a permanent lesson. -> An accident is a huge push on the operating point, but the economic pressure keeps pushing and the memory fades.
- X: A margin of safety that has been crossed many times without harm is too conservative. -> Crossing the margin without harm moves the margin, not the accident boundary. The accident boundary stays where it was.
- X: We should study why systems fail. -> The interesting question is why systems work so well when experience says they should not.

## 9a79dc2e94 | Principles of Technology Leadership | Bryan Cantrill | Monktoberfest 2017
Bryan Cantrill | 51:22 | schema A | regime Complex | visual low
Thesis: Principles are universal truths that must be spelled out even though humans fail them. Organizations that replace them with clever slogans, or treat integrity, decency and the law as obstacles, produce harm. Leaders must live the stated values and treat the law as a constraint.
- X: Principles and values are the same thing, so one word covers both. -> A principle is a truth that does not vary with culture. A value is a relative priority, and two people can rank two good things differently and both be fine.
- X: Stating principles is pointless because we are hypocrites and will not live up to them. -> Hypocrisy is part of the human condition. Without a stated aspiration nobody can live up to it, and the statement becomes the tool for correcting the failure.
- X: A list of leadership principles with catchy verbs makes a strong culture. -> A list of fourteen items that mix values, assertions and contradictions gives no usable guidance. Real principles are integrity, honesty and decency.
- X: A new disruptive company can write its own codes from scratch because it is not burdened by the past. -> A company with no inherited wisdom or humility needs an adult to review its principles. Its own code can justify harm.
- X: What works for software, ripping out what is broken and rewriting it, works for society. -> Society is not software. The law and societal constraints still apply when software runs through the world.

## a327da4180 | "The Hard Parts of Open Source" by Evan Czaplicki
Evan Czaplicki | 47:16 | schema A | regime Complex | visual low
Thesis: Open source conflict is not random rudeness. Two intellectual lineages, distrust of hierarchy and engineered engagement, produce predictable patterns of hurt, and the fix is to design places that are for something, so that angry replies are unreachable. [45:46]
- X: Free labor means you can take as much as you want, so delegate the feedback work to "somebody". -> If you do not pay for labor you get less. Even with unlimited helpers, working well together needs aligned goals and coordination time.
- X: A quick "why don't you just" suggestion is cheap, so answering it should be cheap. -> It takes five minutes to ask and about two pages of careful writing to answer. Roughly 10,000 curious people meet 10 to 20 people who know the full context.
- X: Online argument is a contest of true versus false, and the better argument wins. -> People hold different priorities, such as flexibility versus simplicity. Each judges an argument by their own priorities. Discussion should aim at mutual understanding...
- X: Freedom of choice protects people from manipulation. -> A choice architecture alters behavior in a predictable way while every option stays open. The design of other choice architectures is the response.
- X: An angry reply is just self-expression and cannot be prevented by design. -> If the reply options are fixed by intent, "yell angrily" is not a reachable state in the flow.

## aefc10d130 | DEF CON 19 - Moxie Marlinspike - SSL And The Future Of Authenticity
Moxie Marlinspike | 46:22 | schema A | regime Complex | visual low
Thesis: The certificate authority system fails because it lacks trust agility: users cannot cheaply revise a trust decision or choose their own trust anchor, so inverting who initiates trust, as Convergence does with notaries, fixes what DNSSEC and fewer authorities cannot.
- X: A major breach hurts the authority that suffered it. -> The market did not punish the authority. A browser or user cannot drop a large authority without breaking a quarter to a fifth of the internet, so there is no real san...
- X: A sophisticated, state-level attacker is the threat to certificate security. -> The attacker was a beginner who followed a video tutorial. The real story is that certificates are issued carelessly every day.
- X: Authenticity was a carefully engineered part of SSL. -> The designer says it was added late as a hand wave, for a tiny internet that was expected to have around 10 secure sites.
- X: DNSSEC is distributed, so it removes the centralized authorities. -> Information is distributed but trust stays centralized and hierarchical, and the user loses the ability to remove a party such as the operator of the .com and .net TLDs.
- X: Fewer authorities, or scoped authorities, would fix the system. -> Fewer authorities worsens the scaling problem. Scoping is a low bar because people may not trust their own state either. The missing property is trust agility.

## c5b0990088 | Bret Victor - Inventing on Principle
Bret Victor | 54:20 | schema C | regime Complex | visual high
Thesis: Creators need an immediate connection to what they create, with no delay and nothing hidden between a change and its visible effect, and a person can choose that specific, checkable principle as the guide for a whole working life instead of a skill or a passion.
- X: Coding means typing lines, then compiling and running to see what they did. -> Time in a text editor is spent blind, away from the thing being made. Putting picture and code side by side removes the compile and run step.
- X: Live editing is enough once code changes the picture at once. -> A process in time needs time mapped to space, or the creator still cannot see whether a change works.
- X: Abstract code cannot be seen, so skilled engineers must simulate the computer in their heads. -> The computer can show the concrete value of every variable for an example input.
- X: Circuits are drawn with standard symbols and read by imagining what the electrons do. -> The symbols exist because they are easy to draw with pencil on paper. On a screen, voltage and current can be drawn as data.
- X: A tool is better when the author follows a passion, a skill or a vague aim such as simple or delightful. -> A principle that holds a specific insight gives a yes or no test on any piece of work.

## d1169a82d4 | Domain Modeling Made Functional - Scott Wlaschin
Scott Wlaschin | 51:40 | schema A | regime Complicated | visual low
Thesis: Build the domain model from products and choices in a static type system, so optionality, constraints, linked fields and business rules sit in the design itself, the compiler checks them, and illegal states cannot be written.
- X: A record of strings and a boolean is a design. -> It cannot say which fields are optional, how long a string may be, which fields change together, or when a flag is set. The answers live in scattered code or documents.
- X: Make a type for a pair by writing a class. -> A type is a set of possible values. A pair multiplies the sizes of its parts. A choice adds them.
- X: Null is just a missing string. -> Null is a value that claims to be a string and fails when used. A missing value needs its own choice: something or nothing.
- X: A flag guarded by documentation protects a security rule. -> A wrapper type with a private constructor lets only one service create the value. The rule is then in the design.
- X: The business rule as first stated is the requirement. -> The rule is a first draft. The model forces a precise question, and the business may want a weaker rule.

## dbc4c7e521 | Autonomous Testing and the Future of Software Development - Will Wilson
Will Wilson | 32:02 | schema A | regime Complex | visual low
Thesis: Testing stays miserable because humans hand-write every test; the FoundationDB lesson is to automate test creation, not just execution, so computers explore the vast space of behaviors in parallel and shrink the delay between causing a bug and fixing it.
- X: Software is special because Moore's law gives it exponential growth. -> Exponential growth is common when a technology is primitive. It signals that software is early, not special.
- X: Automated testing is already automated. -> Only the execution of tests is automated. A human still builds every test by hand.
- X: A well written test suite eventually covers what matters. -> Humans who cannot think of all the cases cannot write the tests for them. Tests catch regressions, not unknown unknowns.
- X: A flaky or fragile test is a nuisance you can ignore. -> Ignored tests hide real outages.
- X: Turing's result means software can never test software. -> The objection is nearly trivial. Computers only need to be better, faster, more scalable or different from humans, not perfect.

## dc93eb83f7 | Stanford Lecture: Don Knuth—"A Conjecture That Had To Be True" (2017)
Donald Knuth | 1:07:02 | schema B | regime Multi-regime | visual low
Thesis: A pattern that survives many independent checks feels like it must be true and motivates a conjecture, but agreement is evidence and never proof, so the conjecture needs an explanation and the proof may come from someone else or never.
- X: Simple problems about rectangles were studied to exhaustion long ago. -> Easy, down-to-earth problems are not rare. They come up several times a year, and many stones are still unturned.
- X: To count a huge family of objects you must list them all. -> Sort the objects by a small "type", then count each type exactly with a power-series formula.
- X: If a formula matches a natural quantity to many digits, it is that quantity. -> Agreement to many places can hide a real difference.
- X: A formula that fits M equals 3, 4, 5 and 6 is proven. -> A fit is a reason to ask for an explanation, not an explanation. Someone else may supply the proof.
- X: A conjecture is only worth trusting once it is proved. -> Some statements are overwhelmingly probable and may never get a finite proof.

## df397a54d7 | Robust-first computing: Demon Horde Sort (full version)
Not established by this source | 27:13 | schema C | regime Complex | visual high
Thesis: Computation should give a close answer and keep rebuilding itself rather than trust earlier steps to be right; local elements that each make data slightly better, on a spatial grid with no center, yield a sorter that recovers from damage.
- X: A program must first be correct, then efficient. -> Being robust matters more than being correct. A close answer beats no answer.
- X: A computation needs a central processor and a global address space. -> Each atom sees only its own event window, with itself at 0 0 and no global origin.
- X: A sorter must do the whole sorting job to be useful. -> Each sorter only makes things a little better, like a bucket brigade, using a threshold set by whoever passed through just before.
- X: Damage to memory or hardware must be prevented or detected. -> A system that continually recreates itself does not need to detect damage. Bad atoms are erased and refilled.

## e2d918fc17 | CppCon 2016: Chandler Carruth “Garbage In, Garbage Out: Arguing about Undefined Behavior..."
Chandler Carruth | 57:39 | schema A | regime Complicated | visual low
Thesis: Undefined behavior is only a symptom of an undetected programming error; a language should give a feature a narrow contract only when it is checkable, valuable, easily explained and compatible with existing code.
- X: Undefined behavior is the problem, so the fix is to define all of it. -> The problem is the programming error. Undefined behavior is the symptom. A fully defined language cannot be built, and one platform's definition costs the others.
- X: A wide contract is always the safer choice because every input gets a defined result. -> A defined result can still be a wrong result, and it removes the ability to call the input a bug.
- X: Unsigned is the careful choice for an integer index. -> A narrow signed contract lets the compiler fold the index into a 64-bit addressing mode. Unsigned must keep 32-bit wrap.
- X: A narrow contract is justified because the standard says so. -> A narrow contract is justified only if it passes four principles. The memcpy null rule passes none of them.
- X: If code passed every test on every platform, it is correct. -> Without checking tools, the tests were no evidence about a contract violation. The violation stays latent until infrastructure changes.

## e771c95e73 | Monktoberfest 2016: Bryan Cantrill - Oral Tradition in Software Engineering
Bryan Cantrill | 48:00 | schema A | regime Complex | visual low
Thesis: Software outlives its authors, so the intent behind code must be told as narrative, in comments and recordings, because young engineers want to honor that intent and cannot recover it from the code alone.
- X: Code explains itself, or the authors are not expected to explain it. -> The authors often do not understand it either, and unexplained code is code that its authors do not understand.
- X: Rewriting is easier than reading, so nobody needs the original author's reasoning. -> Code can survive its author as an opaque artifact that others cannot decode, and the cost lands on the next maintainer.
- X: Young engineers do not care about the intent of older engineers. -> Young engineers want to venerate older engineers and abide by their intent, if the intent is told to them.
- X: Early software history is documented well enough to learn from. -> Much of the early tradition was never passed down because software was held in low regard and was proprietary.
- X: Telling a story must be done person to person, so reach is limited. -> A link delivers the exact same story with all its force, so tradition now spreads at internet scale.

## f2aeb9e9c5 | Four Solutions to a Trivial Problem - Guy Steele Jr.
Guy L. Steele, Jr. (introduced by Matt) | 1:01:47 | schema A | regime Complicated | visual low
Thesis: Write programs by saying what to compute, using associative combining operators and independent pieces instead of accumulators, so that sequential or parallel execution becomes a later compiler or runtime decision rather than an early commitment.
- X: A DO loop that adds up numbers is simply the natural way to sum, and we can mark it parallel to speed it up. -> The loop is already a long linear spine of additions. Marking it parallel loses updates through races, and making the update atomic restores correctness but removes th...
- X: Data structure and algorithm are separate choices. -> The data dictates the code. A linked list gives no way to reach the fourth record without chasing pointers, so length is linear in work and delay.
- X: A divide-and-conquer solution needs the full internal structure of each half. -> Only a small abstraction is needed, such as the water already held and the outline, as long as combining two of them gives another of the same kind.
- X: The sweeps in the water problem are just loops, so they are sequential. -> A left-to-right MAX sweep is a parallel prefix. A monoid-cached tree plus a top-down pass computes it in a logarithmic number of jumps.
- X: Parallelism needs a clever, hand-tuned parallel algorithm. -> A solution written with prefix, suffix, zip and a big sigma commits to neither strategy. Inlining sequential versions plus loop fusion gives the two-pass sequential co...

## fc4a6d2d10 | The Do's and Don'ts of Error Handling • Joe Armstrong • GOTO 2018
Joe Armstrong | 45:31 | schema A | regime Complex | visual low
Thesis: Failure cannot be eliminated, and one computer cannot survive its own failure, so build systems from isolated concurrent processes that detect an error, crash immediately, and let a supervisor elsewhere repair them, guarded by a tiny correct error kernel and by contracts that assign blame. [22:49]
- X: Good type systems and proofs are enough to make software reliable. -> A proof shows internal self-consistency, not that the program solves the real problem. Hardware can still be hit by lightning, and large assemblies of small proven thi...
- X: When a program meets an error it should try to repair itself in place. -> The process that found the error may be the one that is broken. Trying to fix it makes matters worse, so crash and let another process repair it.
- X: Replicating hardware is a hardware problem and software errors are rare by comparison. -> Hardware failure is uncommon and can be reduced by independent replication. Software fails far more often, so the design must assume software errors.
- X: More numeric precision or matching results in two precisions shows the answer is right. -> A program can deliver a wrong value without crashing. These silent and deadly errors are worse than noisy errors that crash.
- X: A client and a server with message formats described in JSON, XML or ASN.1 is a complete interface. -> Formats say nothing about the order of messages. A protocol is a contract, and a contract checker between client and server can assign blame.

## fd8e231c5f | Replace Your Exploit-Ridden Firmware with Linux - Ronald Minnich, Google
Ronald Minnich | 38:03 | schema A | regime Complicated | visual low
Thesis: Between Linux and the hardware sit proprietary kernels that run above Linux and can persist exploits in flash, so strip or redirect them, make a Linux kernel the thing that boots, and write the userland in Go.
- X: A compromised machine is fixed by wiping the disk. -> Exploits in the motherboard flash survive a disk format, so the only way out is to shred the board.
- X: Linux controls the machine because it runs at ring zero. -> Below Linux there are at least two and a half proprietary kernels at higher privilege that can control and manipulate Linux.
- X: A vendor fix means the bug is gone. -> A fix that needs a firmware refresh does not reach every machine, and the speaker does not believe a billion machines were refreshed.
- X: The ME has to stay, so nothing can be done about it. -> The ME cannot be removed, but everything after its first signed piece can be removed, and the platform still comes up.
- X: Firmware needs per-board tuning and a heavy firmware stack. -> A Linux kernel entered through the well-defined boot interface works across a tiny board and a big server.
