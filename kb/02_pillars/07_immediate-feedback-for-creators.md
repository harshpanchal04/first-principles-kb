# 07 Immediate feedback between a change and its effect

## Pillar System Map

```mermaid
flowchart TD
    A["Delay between change and effect"] -->|"forces guessing"| B["Ideas die before they are tried"]
    C["Hidden state"] -->|"forces simulation in the head"| B
    D["Live view of code and data"] -->|"removes the delay"| E["Discovery and fast debugging"]
    F["Concrete values and time drawn as space"] -->|"remove the hidden state"| E
    G["Generated tests on many cores"] -->|"shrink the gap from cause to fix"| E
    H["Usable first step and local adaptation"] -->|"bring more people into the loop"| E
    E -->|"depends on"| I["Truthful signals and a recovery path"]
    I -->|"guards against"| J["Fast but wrong feedback"]
    J -->|"hides failure behind a good looking result"| C
```

Read the map from the left: delay and hidden state starve the creator of information, four remedies feed discovery, and discovery stays safe only if the signal is truthful and a mistake can be undone.

## Prerequisites & Learning Objectives

**Finish first:** [How representation and contracts shape what you can reason about](06_representation-shapes-reasoning.md). This chapter assumes you accept that the form in which a system is shown to you limits what you can reason about. Here the question is how fast and how honestly that form answers back when you change something.

After this chapter you can:

- After this chapter you can state the immediate connection principle and the two things it forbids, delay and hidden state.
- After this chapter you can explain why a loop of a second or two changes what a creator tries, using the Smalltalk and Compiler Explorer cases.
- After this chapter you can name three ways to make hidden state visible: concrete values beside code, time mapped to space, and comparison against a shadow of the old result.
- After this chapter you can argue that testing is a feedback delay problem and say what generating tests changes compared with running tests.
- After this chapter you can find the cases where fast feedback misleads or is unsafe, and name what the system needs to survive them.
- After this chapter you can judge whether a tool lets a newcomer act before they know its vocabulary.

## Bedrock Axioms & Progressive Mental Architecture

**Axiom 1. Discovery needs sight.** A creator can find only what they can see, and an idea that has to wait for its result may never be tried. [Bret Victor - Inventing on Principle](../01_talks/c5b0990088_bret-victor-inventing-on-principle.md) [01:43] states the principle: creators need an immediate connection to what they create, so the effect of a change or decision shows at once, with no delay and nothing hidden. The same talk says you cannot discover anything if you cannot see what you are doing [04:50]. Victor's example is a blossom count: moving the number around 20 produced a shimmering effect that looked like wind, found only because the number moved live [04:50]. He adds that ideas start tiny and weak, so any delay between thinking and seeing means a whole world of ideas will never be thought [08:42]. Everything below rests on this: feedback is a condition for finding things, not a convenience.

**Axiom 2. The length of the loop is a design parameter, and a loop of seconds changes behavior.** If discovery needs sight, the time to sight sets how many ideas a person can afford to try. Victor calls the old loop blind: type, imagine, compile, run, with most of the time spent away from the thing being made [02:28]. [Alto System Project: Dan Ingalls demonstrates Smalltalk](../01_talks/779662ec38_alto-system-project-dan-ingalls-demonstrates-smalltalk.md) [116:12] reports that the turnaround for a change was typically a second or two, and the card ties that liveness to creativity and leverage. Ingalls fixed smooth scrolling for a visitor during a lunch break by changing a number to floating point [46:55]. Compare [CppCon 2019: Matt Godbolt “Compiler Explorer: Behind The Scenes”](../01_talks/24d403c263_cppcon-2019-matt-godbolt-compiler-explorer-behind-the-scenes.md) [03:19]: a Unix watch command re-ran the compiler every two seconds beside an editor, which tested the assumption that a compiler is too slow to experiment with [04:06]. That loop grew into a service with a biggest week of 1.177 million compiles [37:58]. Two different decades and tools reached a similar loop length.

**Axiom 3. Hidden state is delay in another form.** Even with a fast loop, a creator who cannot see the values must simulate them. Victor says skilled engineers are largely people who are good at playing computer [17:18]. His remedy is to let the machine show the concrete value beside the code: for an array a to f and key d, the line that sets high shows 5 [18:04], and the line that computes the middle shows 2.5, so the rounding bug is caught the second it is typed [18:51]. For processes in time he says you must map time to space [13:26], and for comparison he gives two golden rules, show the data and show comparisons [25:54]. Ingalls reaches the same place from another side. Because a stack frame is an ordinary object, the debugger is ordinary Smalltalk that can read a suspended process [33:55]. Hiding state and adding delay both remove the creator's view, so the remedy to both is the same: bring the state onto the screen.

**Axiom 4. The cost of a bug rises with the time since its cause, so feedback must also reach the bug.** Axioms 1 to 3 describe a person at a live tool. [Autonomous Testing and the Future of Software Development - Will Wilson](../01_talks/dbc4c7e521_autonomous-testing-and-the-future-of-software-development-wi.md) [27:12] states that the effort to fix a bug is strongly tied to how long it has been since the bug was caused. The best case is a pre-submit hook with the diff in front of you, and the worst is a call at night from the largest customer years later [27:59]. Wilson's claim is that today only the execution of tests is automated, while a human still writes each test [14:05]. People are bad at thinking through all branches of control flow, so they cannot write the tests that would catch their unknown unknowns [12:30]. FoundationDB instead built a system that forever generates new tests [15:38], and because the work is embarrassingly parallel, a million CPU seconds can finish in one or five seconds [28:47]. Here compute buys a shorter loop for bugs the creator did not think to look for.

**Axiom 5. A feedback tool must be usable early and adaptable by its users.** A fast loop helps only the people who can enter it. [Evan Czaplicki - Let's be mainstream! User focused design in Elm - Curry On](../01_talks/85425dbda8_evan-czaplicki-let-s-be-mainstream-user-focused-design-in-el.md) [08:41] defines usability as the time from a novice to a product you can show friends. His StartApp example needs a model, a view and an update, and a Swift programmer added a reset button about two minutes in by copying the pattern [16:24]. He argues users can use a pattern before they learn its general name [26:29]. [A Conversation with Stewart Brand (Devcon4)](../01_talks/605919292f_a-conversation-with-stewart-brand-devcon4.md) [07:49] gives the same idea in a wider frame: good tools confer agency, the sense of freedom to choose and try. Brand says to get invited and then watch locals transform the tool to suit their culture [37:29]. Czaplicki's design loop is the product-level version of Axiom 1: start minimal, watch concrete issues in practice, then add power [35:41].

**Axiom 6. Fast feedback is valuable only if it is truthful and recoverable.** Speed and sight are not enough, because a fast signal can be wrong and a fast edit can be fatal. Ingalls says editing a live system is dangerous: a wrong character had already caused trouble once, and one must be careful or ready to bail out [40:33]. At the end of the session a compiled change could not be reverted, so quitting and resuming was the only route [124:49]. Godbolt shows the other failure: after a CloudFront change he reloaded the site and it looked fine, but he woke 8 hours and 14 minutes later to a broken site, because the edge nearest him had not updated [48:44]. Axiom 6 qualifies the five before it. The principle in Axiom 1 says the effect must be visible, and the sections below show cases where a visible effect is not the real effect.

## Genuine Tensions, Regime Boundaries & Broken Binaries

**Tension 1. Show the human versus replace the human.** Victor wants the creator to see concrete values so they no longer need to play computer [17:18]. [Autonomous Testing and the Future of Software Development - Will Wilson](../01_talks/dbc4c7e521_autonomous-testing-and-the-future-of-software-development-wi.md) [11:43] says humans are astonishingly bad at thinking through all branches of control flow, and that tests written by those humans cannot cover unknown unknowns [12:30]. The diagnosis is close: a person cannot hold the program in their head. The remedies differ. Victor keeps a person in a tight loop with the picture, and Wilson takes the exploration away from the person. Neither card tests the other's claim. Whether a live view helps with a space of 256 to the power of the input bytes received [20:16] is Not established by these sources.

> **Synthesis Note:** The two remedies cover different questions. A live display answers what this change does to this example. A generator answers what this change does to examples nobody picked. Wilson himself says to keep the hand-crafted suite [25:39], which fits using both.

**Tension 2. Liveness versus safety.** [Alto System Project: Dan Ingalls demonstrates Smalltalk](../01_talks/779662ec38_alto-system-project-dan-ingalls-demonstrates-smalltalk.md) [125:34] ends with the system faithfully preserving a faulty state, which Ingalls calls the downside of live changes. Victor, by contrast, argues that live code is still not enough when time is involved, since a rewind slider that replays recorded input is not good enough [12:39]. His talk does not discuss the cost of building live tools or cases where feedback cannot be immediate, such as slow simulations (the card's own note). So the answer to who is right depends on the regime, which the cards do not fully give.

**Tension 3. Anticipate problems versus wait for them.** [A Conversation with Stewart Brand (Devcon4)](../01_talks/605919292f_a-conversation-with-stewart-brand-devcon4.md) [44:33] says that over-anticipating problems designs freedom out of the system, with the steak knife cage fable as the example [43:46]. The host answers that social media shows problems that should have been anticipated [46:07]. [Autonomous Testing and the Future of Software Development - Will Wilson](../01_talks/dbc4c7e521_autonomous-testing-and-the-future-of-software-development-wi.md) [12:30] argues that unknown unknowns are the costly ones. [CppCon 2019: Matt Godbolt “Compiler Explorer: Behind The Scenes”](../01_talks/24d403c263_cppcon-2019-matt-godbolt-compiler-explorer-behind-the-scenes.md) [50:14] supplies a case where nobody watched a credit balance and it drained in 10 days.

> **Synthesis Note:** Brand warns against guarding against imagined problems, and Godbolt describes an unmonitored real one. These are not opposed if the guard is a cheap signal rather than a restriction. A monitor on a quota blocks no user, so it does not design freedom out. This is my reading, and Brand does not discuss monitoring.

**Tension 4. Which delay counts.** Victor measures delay between a thought and a picture [08:42]. Czaplicki measures delay between a novice's start and a showable product [08:41]. A tool with a one-second loop and a year of learning, as Czaplicki reports for Haskell [11:47], is fast only for its experts.

**Regime boundaries.** The cards label Victor, Wilson, Brand and Czaplicki as Complex, and Ingalls and Godbolt as multi-regime. Complex fits the claim that discovery needs probing: you cannot predict which blossom count gives the wind effect [04:50], and Wilson's explorer must be tuned until faults are frequent enough to be interesting but not so frequent that no progress is made [21:03]. Immediate feedback wins where the effect is cheap to compute and the signal is the real result. It fails where the signal comes from a cache or proxy of the real system [48:44], where a monitor is missing [50:14], and where the software was not built in a testable form, which Wilson says makes retrofitting almost impossible [22:36]. Whether any part of this chapter applies in a Clear, Complicated or Chaotic regime is Not established by these sources.

**False trade-offs removed by design.**

- **Simple for newcomers versus powerful for experts.** Czaplicki says a simpler foundation produces simpler code in practice [40:18], and the Elm architecture came from a minimal answer to the counter list problem [36:27]. Ingalls puts only a small stepping kernel into scarce microcode and leaves the rest editable [62:43].
- **Fast loop versus rigorous checking.** Wilson says the checking can be moved to many cores so it finishes in seconds [28:47].
- **Live editing versus recovery.** Ingalls found no revert for a compiled change [124:49].

> **Synthesis Note:** The last item shows a trade-off that looks real in the Smalltalk session but is a missing feature, not a law. The visible failure was the lack of a saved state to return to, and a checkpoint would remove the choice between liveness and safety. The cards do not say whether such a checkpoint would have been affordable on that hardware.

## Worked Example + Counterexample

**Worked example. Writing binary search at a live display.** This follows the case in [Bret Victor - Inventing on Principle](../01_talks/c5b0990088_bret-victor-inventing-on-principle.md).

1. **Remove delay (Axiom 2).** The code and its result sit side by side with no compile and run step [03:13].
2. **Remove hidden state (Axiom 3).** For the array a to f and key d, the line that sets high shows 5 beside it [18:04].
3. **Catch the bug at typing time (Axioms 1 and 3).** The line that computes the middle shows 2.5. Adding the floor function gives 2, and Victor says he caught the bug the second it was typed [18:51].
4. **See the loop in space (Axiom 3).** A loop that runs three times shows three columns, where low and high tighten until the index is returned [20:22].
5. **Probe the unexpected input.** With a key G that is not in the array, the loop never exits, because the only exit is finding the key. The faulty iteration shows low greater than high, so the loop condition becomes low less than or equal to high and the function returns a not found value [21:53].

> **Synthesis Note:** Step 5 depends on the creator thinking of G. Victor's display makes the failure obvious once G is typed, but it does not generate G. Wilson's claim that humans cannot think of all the cases [12:30], and his example of property-based search for counterexamples [17:09], suggest a generator would try keys that are absent. This joins two talks and neither card says it.

**Counterexample. The change that looked right.** The reasoning "I see the effect at once, so the change is safe" fails in [CppCon 2019: Matt Godbolt “Compiler Explorer: Behind The Scenes”](../01_talks/24d403c263_cppcon-2019-matt-godbolt-compiler-explorer-behind-the-scenes.md) [48:44]. After a CloudFront change the speaker reloaded and saw a working site. The edge cache nearest them had not updated yet, so the immediate signal described the wrong part of the system. They found the site broken 8 hours and 14 minutes later [48:44]. A second case has the same shape. The site stayed up while a bandwidth credit balance drained over 10 days after an operating system upgrade changed NFS cache defaults, and no monitor existed [50:14]. Amazon's own status page kept saying everything was fine during an s3 outage because it depended on s3 and CloudFront cache [51:00].

Why the reasoning fails: Axioms 1 to 3 assume the visible effect is the real effect. Axiom 6 is the missing condition. Immediate feedback removes delay between you and a signal, but it does not guarantee the signal covers every layer. The cards also show Wilson's version: a test that keeps passing for a different reason than before gives false confidence, and people do not have a great answer to this [10:57]. Whether a live tool could show the state of every cache layer at once is Not established by these sources.

## Prediction & Applied Drills

**D1 (prediction).** A team changes a routing rule at a CDN layer, reloads the page from their own desk, and sees the new behavior. Before you look at the talks again, predict what the reload proves about users in other regions, and what you expect to find several hours later if the check was the only one.

**D2 (prediction).** A binary search is written at a live display that shows the value of every variable beside each line. The array is a to f. Predict, before running it, which displayed values will first reveal a fault when the key is absent from the array, and what the loop does if that fault is left in.

**D3 (applied).** Pick a pipeline or service you work on. Measure, with a clock, the minutes between changing one line or one config value and seeing the effect. List each piece of hidden state between the change and the result. Redesign one step so that a concrete value for one example input shows beside the change, and say what you would measure to confirm that the loop got shorter.

**D4 (prediction).** A test generator injects process crashes at random into a distributed system and checks an invariant at the end of each run. Predict what you will see in the results if crashes are far too rare, and what you will see if they are far too frequent. Say which of the two looks like success to the team.

**D5 (applied).** Choose a system that you can edit while it runs, such as a notebook, a live configuration store or an interactive session. List what happens when a wrong edit is made at each step of a typical change. Design a recovery path, and state which state it must save before the edit and how a person would use it during an incident.

**D6 (applied).** Take the first screen of a README or tool introduction that you wrote or use. Count the terms a busy reader must look up before the first sentence maps to a problem they have today. Rewrite the opening so that a newcomer can act first and learn the name later, and state how you would time the novice to a showable result.
