### D1
**Key points:**
- The accident boundary does not move, because the technology and nature of the system did not change. The threshold, which is the marginal boundary, moves inward.
- With the margin closer to the accident boundary, the random motion of the operating point lands on an accident more easily.
- An outage fades from memory over weeks and months while the economic push stays, so nothing pushes the point back for long.
**Common traps:**
- Saying that many harmless crossings prove the old threshold was wrong and the system is safer than believed.
- Saying that a new rule or a safety meeting restores the margin for good.
**Sources:** `[Velocity NY 2013: Richard Cook, "Resilience In Complex Adaptive Systems"](../01_talks/973696ba3c_velocity-ny-2013-richard-cook-resilience-in-complex-adaptive.md) [14:48]` `[Velocity NY 2013: Richard Cook, "Resilience In Complex Adaptive Systems"](../01_talks/973696ba3c_velocity-ny-2013-richard-cook-resilience-in-complex-adaptive.md) [15:33]` `[Velocity NY 2013: Richard Cook, "Resilience In Complex Adaptive Systems"](../01_talks/973696ba3c_velocity-ny-2013-richard-cook-resilience-in-complex-adaptive.md) [09:22]`

### D2
**Key points:**
- Candidate items are expiry dates, mandatory upgrade times, credit or bandwidth balances and quotas, and features not tried since install.
- Each item needs a signal that reaches a named person before the threshold fires, because operators cannot act on a quantity that nothing reports.
- A good redesign exercises the item on purpose, for example by testing the feature, since untried features often do not work as advertised.
**Common traps:**
- Listing only components that already have dashboards.
- Adding an alert that goes to a shared channel with no owner.
**Sources:** `[Velocity 2012: Richard Cook, "How Complex Systems Fail"](../01_talks/2d3534379e_velocity-2012-richard-cook-how-complex-systems-fail.md) [08:41]` `[Velocity 2012: Richard Cook, "How Complex Systems Fail"](../01_talks/2d3534379e_velocity-2012-richard-cook-how-complex-systems-fail.md) [11:00]` `[CppCon 2019: Matt Godbolt “Compiler Explorer: Behind The Scenes”](../01_talks/24d403c263_cppcon-2019-matt-godbolt-compiler-explorer-behind-the-scenes.md) [50:14]`

### D3
**Key points:**
- The first failure appears at the one-year anniversary of install, not on a calendar date, and every unit crosses it at nearly the same time.
- Running units keep working at the moment of rollover. A unit fails when someone tries to change something on it, so the count grows quickly once changes begin.
- With a technician the fault is a short hiccup, fixed by tweaking the value on every unit. With none, nearly all units are down after several hours.
**Common traps:**
- Predicting failure on January 1st.
- Predicting that a first-year test would have caught it.
**Sources:** `[Velocity 2012: Richard Cook, "How Complex Systems Fail"](../01_talks/2d3534379e_velocity-2012-richard-cook-how-complex-systems-fail.md) [06:22]` `[Velocity 2012: Richard Cook, "How Complex Systems Fail"](../01_talks/2d3534379e_velocity-2012-richard-cook-how-complex-systems-fail.md) [08:41]` `[Velocity 2012: Richard Cook, "How Complex Systems Fail"](../01_talks/2d3534379e_velocity-2012-richard-cook-how-complex-systems-fail.md) [09:29]`

### D4
**Key points:**
- Fault trees, diagrams and design intent belong to the system as imagined. Reviews after failure in that model explain little about what operators did.
- The system as found includes what operators monitored, adapted and learned, and the maintenance that never stops.
- A complete rewrite names the shift workers and their actions, since designers rarely meet the community whose learning sustains resilience.
**Common traps:**
- Treating the root cause field of the report as the whole story.
- Leaving out actions that worked, because success is rarely examined.
**Sources:** `[Velocity 2012: Richard Cook, "How Complex Systems Fail"](../01_talks/2d3534379e_velocity-2012-richard-cook-how-complex-systems-fail.md) [16:26]` `[Velocity 2012: Richard Cook, "How Complex Systems Fail"](../01_talks/2d3534379e_velocity-2012-richard-cook-how-complex-systems-fail.md) [18:00]` `[Velocity 2012: Richard Cook, "How Complex Systems Fail"](../01_talks/2d3534379e_velocity-2012-richard-cook-how-complex-systems-fail.md) [00:53]`

### D5
**Key points:**
- With independent failures the joint probability is 10 to the minus 9 for three replicas, by the same multiplication that gives 10 to the minus 6 for two.
- With a shared flaw that fires under identical conditions, the replicas fail together, so the joint probability is close to that of one replica and the multiplication does not apply.
- The first number depended on independence of failures.
**Common traps:**
- Multiplying probabilities without checking that failures are independent.
- Treating three copies of the same software as three independent units.
**Sources:** `[The Do's and Don'ts of Error Handling • Joe Armstrong • GOTO 2018](../01_talks/fc4a6d2d10_the-do-s-and-don-ts-of-error-handling-joe-armstrong-goto-201.md) [01:49]` `[Cybersecurity as Realpolitik by Dan Geer presented at Black Hat USA 2014](../01_talks/3b92fecad4_cybersecurity-as-realpolitik-by-dan-geer-presented-at-black.md) [51:13]` `["Testing Distributed Systems w/ Deterministic Simulation" by Will Wilson](../01_talks/1f0cdbfa8e_testing-distributed-systems-w-deterministic-simulation-by-wi.md) [25:30]`

### D6
**Key points:**
- Check from more than one place, since the edge nearest the author can show the change while the rest of the world is broken.
- Plan for a long propagation delay. The cited change was found broken 8 hours and 14 minutes later.
- Run the monitor on a path that does not share the cache or the provider with the service, because a status page can depend on the thing it reports on.
- Name a person who is awake, or an automatic stop, for the window while layers update.
**Common traps:**
- Reloading the page and calling the change verified.
- Putting the alert on the same cache and provider as the service.
**Sources:** `[CppCon 2019: Matt Godbolt “Compiler Explorer: Behind The Scenes”](../01_talks/24d403c263_cppcon-2019-matt-godbolt-compiler-explorer-behind-the-scenes.md) [48:44]` `[CppCon 2019: Matt Godbolt “Compiler Explorer: Behind The Scenes”](../01_talks/24d403c263_cppcon-2019-matt-godbolt-compiler-explorer-behind-the-scenes.md) [51:00]` `[Velocity 2012: Richard Cook, "How Complex Systems Fail"](../01_talks/2d3534379e_velocity-2012-richard-cook-how-complex-systems-fail.md) [09:29]`

### D7
**Key points:**
- Ignoring the error is bad, and repairing in place can give a worse state, because the process that found the error may be the broken one.
- Logging the reason to stable storage and crashing is safe only if processes are isolated and linked, so that a supervisor elsewhere is told and restarts the failed one. In a single thread a crash loses everything.
- A wrong value with no error never triggers any of the three paths, so it is worse than a noisy crash, and an invariant check is what turns it into a noisy one.
**Common traps:**
- Choosing repair in place because it keeps the service running.
- Assuming crash and restart works in a sequential program with no isolation.
**Sources:** `[The Do's and Don'ts of Error Handling • Joe Armstrong • GOTO 2018](../01_talks/fc4a6d2d10_the-do-s-and-don-ts-of-error-handling-joe-armstrong-goto-201.md) [25:54]` `[The Do's and Don'ts of Error Handling • Joe Armstrong • GOTO 2018](../01_talks/fc4a6d2d10_the-do-s-and-don-ts-of-error-handling-joe-armstrong-goto-201.md) [26:40]` `[The Do's and Don'ts of Error Handling • Joe Armstrong • GOTO 2018](../01_talks/fc4a6d2d10_the-do-s-and-don-ts-of-error-handling-joe-armstrong-goto-201.md) [32:58]`
