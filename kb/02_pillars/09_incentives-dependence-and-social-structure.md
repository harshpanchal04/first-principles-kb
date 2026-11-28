# 09 Incentives, dependence and social structure shape outcomes

## Pillar System Map

```mermaid
flowchart TD
    A["Who depends on whom"] -->|"sets"| B["Who can sanction whom"]
    A -->|"sets"| C["Which behaviour gets rewarded"]
    B -->|"fails when removal breaks too much"| D["No consequence for failure"]
    C -->|"is shaped by"| E["Peer ties and choice architecture"]
    D -->|"allows"| F["Harm without any rule broken"]
    E -->|"produces"| F
    G["Hidden layers below the visible system"] -->|"add unseen dependence to"| A
    H["Bounded dependence and cheap exit"] -->|"rewrites"| A
    I["Reachable states and link design"] -->|"rewrites"| E
    J["Cheap signals and clever slogans"] -->|"hide the gap that feeds"| F
```

Read the map from the top left: dependence decides who can punish and who is rewarded, and the two boxes H and I are the levers a designer pulls.

## Prerequisites & Learning Objectives

**Prerequisites:** None. This is a starting pillar, and no other pillar is listed as building on it.

After this chapter you can:

- After this chapter you can name the party a decision maker actually depends on, and test whether that party matches the one the system claims to serve.
- After this chapter you can decide whether a sanction is real by asking whether applying it would break something the sanctioner needs.
- After this chapter you can explain why a patch, a policy or a pay incentive can fail to reach the layer where the problem sits.
- After this chapter you can predict whether a behaviour change will stick by looking at the strong ties and the choice architecture around the people involved.
- After this chapter you can propose a structural fix, such as cheap exit, bounded dependence or unreachable bad states, and say where evidence is still needed before building it.

## Bedrock Axioms & Progressive Mental Architecture

**Axiom 1. A decision maker follows the party it depends on, not the party it is said to serve.**
[Republic, Lost | Lawrence Lessig | Talks at Google](../01_talks/1a05fb1313_republic-lost-lawrence-lessig-talks-at-google.md) [19:10] draws a third node between people and government, the funders, and calls the result dependence corruption because the wrong dependence sits inside a lawful system.
Members spend 30 to 70 percent of their time raising money, and only 0.05 percent of Americans maxed out in 2010 ([Republic, Lost | Lawrence Lessig | Talks at Google](../01_talks/1a05fb1313_republic-lost-lawrence-lessig-talks-at-google.md) [20:44]).
[Cybersecurity as Realpolitik by Dan Geer presented at Black Hat USA 2014](../01_talks/3b92fecad4_cybersecurity-as-realpolitik-by-dan-geer-presented-at-black.md) [50:28] states the general form: the root cause of risk is dependence, most of all dependence on expectations of system state.
No law needs to break for the outcome to bend.

**Axiom 2. A sanction exists only if the sanctioner can apply it without breaking itself.**
This rests on Axiom 1, because a dependence that cannot be cut cannot be punished.
In [DEF CON 19 - Moxie Marlinspike - SSL And The Future Of Authenticity](../01_talks/aefc10d130_def-con-19-moxie-marlinspike-ssl-and-the-future-of-authentic.md) [11:04] the breached certificate authority lost no customers and was not sued.
The reason is mechanical: deleting it from the browser would make a quarter to a fifth of the internet disappear ([DEF CON 19 - Moxie Marlinspike - SSL And The Future Of Authenticity](../01_talks/aefc10d130_def-con-19-moxie-marlinspike-ssl-and-the-future-of-authentic.md) [24:51]).
The same shape appears in Congress: members plan to become lobbyists, with 50 percent of Senators and 42 percent of House members doing so between 1998 and 2004, so the people who could change the rule will not ([Republic, Lost | Lawrence Lessig | Talks at Google](../01_talks/1a05fb1313_republic-lost-lawrence-lessig-talks-at-google.md) [30:55]).

**Axiom 3. The dependence you cannot see or inspect is usually the one with the most privilege.**
This rests on Axiom 2, because an uninspectable layer cannot be sanctioned or replaced.
[Replace Your Exploit-Ridden Firmware with Linux - Ronald Minnich, Google](../01_talks/fd8e231c5f_replace-your-exploit-ridden-firmware-with-linux-ronald-minni.md) [01:34] counts at least two and a half proprietary kernels between Linux and the hardware.
A vendor fix that needs a firmware refresh does not reach every machine ([Replace Your Exploit-Ridden Firmware with Linux - Ronald Minnich, Google](../01_talks/fd8e231c5f_replace-your-exploit-ridden-firmware-with-linux-ronald-minni.md) [05:25]).
The victim also tends not to see the failure: 70 to 80 percent of breaches are found by unrelated third parties ([Cybersecurity as Realpolitik by Dan Geer presented at Black Hat USA 2014](../01_talks/3b92fecad4_cybersecurity-as-realpolitik-by-dan-geer-presented-at-black.md) [18:44]).

**Axiom 4. Behaviour follows peer ties and choice architecture, not information or individual virtue.**
This rests on Axioms 1 to 3 applied to people instead of components: a person depends on peers and on the interface in front of them.
[Social Physics: How Good Ideas Spread | Sandy Pentland | Talks at Google](../01_talks/23e7306d8f_social-physics-how-good-ideas-spread-sandy-pentland-talks-at.md) [13:10] says incentives that modify interactions are generically more than twice as efficient as incentives to individuals.
A reward that went to a buddy was four times more efficient than paying individuals, and activity stayed up after the money stopped ([Social Physics: How Good Ideas Spread | Sandy Pentland | Talks at Google](../01_talks/23e7306d8f_social-physics-how-good-ideas-spread-sandy-pentland-talks-at.md) [15:27]).
[Social Physics: How Good Ideas Spread | Sandy Pentland | Talks at Google](../01_talks/23e7306d8f_social-physics-how-good-ideas-spread-sandy-pentland-talks-at.md) [17:46] adds that a message to 61 million people had almost no effect except through close friends.
On the design side, a nudge alters behaviour predictably while forbidding no option (["The Hard Parts of Open Source" by Evan Czaplicki](../01_talks/a327da4180_the-hard-parts-of-open-source-by-evan-czaplicki.md) [29:38]).
The viral loop mixes extremes, strips context and limits feedback because engagement is rewarded (["The Hard Parts of Open Source" by Evan Czaplicki](../01_talks/a327da4180_the-hard-parts-of-open-source-by-evan-czaplicki.md) [36:34]).

**Axiom 5. A durable fix changes the structure: bound the dependence, make exit cheap or make bad states unreachable.**
This rests on Axioms 2 and 4, because if sanctions fail and behaviour follows structure, only a structural change moves outcomes.
[Cybersecurity as Realpolitik by Dan Geer presented at Black Hat USA 2014](../01_talks/3b92fecad4_cybersecurity-as-realpolitik-by-dan-geer-presented-at-black.md) [51:13] says that if dependence is not bounded, common mode failure is invited.
Trust agility means a trust decision can be revised at any time and the user picks the anchor ([DEF CON 19 - Moxie Marlinspike - SSL And The Future Of Authenticity](../01_talks/aefc10d130_def-con-19-moxie-marlinspike-ssl-and-the-future-of-authentic.md) [26:24]).
In the notary design the more notaries a user configures, the better off the user is ([DEF CON 19 - Moxie Marlinspike - SSL And The Future Of Authenticity](../01_talks/aefc10d130_def-con-19-moxie-marlinspike-ssl-and-the-future-of-authentic.md) [42:34]).
In a flow built around intent, "yell angrily" is not a state, so it is unreachable (["The Hard Parts of Open Source" by Evan Czaplicki](../01_talks/a327da4180_the-hard-parts-of-open-source-by-evan-czaplicki.md) [41:54]).
[A Conversation with Stewart Brand (Devcon4)](../01_talks/605919292f_a-conversation-with-stewart-brand-devcon4.md) [20:18] gives the same instinct in general form: the hack is a better tool that works around what is not working.
[Evan Czaplicki - Let's be mainstream! User focused design in Elm - Curry On](../01_talks/85425dbda8_evan-czaplicki-let-s-be-mainstream-user-focused-design-in-el.md) [12:32] applies it to adoption: aim at what the target audience needs, not at moving a small existing group.

**Axiom 6. Stated principles and cheap signals do not replace evidence about the real dependence.**
This rests on Axiom 5, because a structural fix built on a wrong picture of the dependence is another slogan.
[Principles of Technology Leadership | Bryan Cantrill | Monktoberfest 2017](../01_talks/9a79dc2e94_principles-of-technology-leadership-bryan-cantrill-monktober.md) [28:05] rejects "are right a lot" as a naked assertion, and [Principles of Technology Leadership | Bryan Cantrill | Monktoberfest 2017](../01_talks/9a79dc2e94_principles-of-technology-leadership-bryan-cantrill-monktober.md) [15:36] says a leader must live the values the leader states.
[Office Hours at Startup School 2013 with Paul Graham and Sam Altman](../01_talks/3cbdd23dbf_office-hours-at-startup-school-2013-with-paul-graham-and-sam.md) [08:30] shows the same point for business claims: recruiter talk is cheap and the model is validated only by placements.
[A Conversation with Stewart Brand (Devcon4)](../01_talks/605919292f_a-conversation-with-stewart-brand-devcon4.md) [44:33] warns the other way: if you over anticipate problems you design freedom out of the system.

## Genuine Tensions, Regime Boundaries & Broken Binaries

**Tension 1. Tools and freedom versus choice architecture.**
[A Conversation with Stewart Brand (Devcon4)](../01_talks/605919292f_a-conversation-with-stewart-brand-devcon4.md) [07:49] says the Whole Earth Catalog and blockchain confer agency, the freedom to choose.
["The Hard Parts of Open Source" by Evan Czaplicki](../01_talks/a327da4180_the-hard-parts-of-open-source-by-evan-czaplicki.md) [21:49] traces the same catalog into the freedom lineage and says that lineage is not set up to guard against a choice architecture that predictably alters behaviour (["The Hard Parts of Open Source" by Evan Czaplicki](../01_talks/a327da4180_the-hard-parts-of-open-source-by-evan-czaplicki.md) [38:50]).
Both talks are rated Complex, so no talk settles it.

**Tension 2. Anticipate or wait.**
[A Conversation with Stewart Brand (Devcon4)](../01_talks/605919292f_a-conversation-with-stewart-brand-devcon4.md) [44:33] says to wait for real problems.
[Cybersecurity as Realpolitik by Dan Geer presented at Black Hat USA 2014](../01_talks/3b92fecad4_cybersecurity-as-realpolitik-by-dan-geer-presented-at-black.md) [35:06] wants embedded systems to carry a remote interface or a finite lifetime before they fail.
Brand's host answers that social media shows problems that should have been anticipated ([A Conversation with Stewart Brand (Devcon4)](../01_talks/605919292f_a-conversation-with-stewart-brand-devcon4.md) [46:07]).
Geer admits that wisdom has no supply, because nobody has lived in a fully connected world ([Cybersecurity as Realpolitik by Dan Geer presented at Black Hat USA 2014](../01_talks/3b92fecad4_cybersecurity-as-realpolitik-by-dan-geer-presented-at-black.md) [53:33]).

**Tension 3. Engage the institution or go around it.**
[A Conversation with Stewart Brand (Devcon4)](../01_talks/605919292f_a-conversation-with-stewart-brand-devcon4.md) [24:58] calls walking away an adolescent move and [A Conversation with Stewart Brand (Devcon4)](../01_talks/605919292f_a-conversation-with-stewart-brand-devcon4.md) [25:45] frames compromise as maturity.
[Republic, Lost | Lawrence Lessig | Talks at Google](../01_talks/1a05fb1313_republic-lost-lawrence-lessig-talks-at-google.md) [51:21] concludes that reform will not come from an insider and takes the Article Five route instead ([Republic, Lost | Lawrence Lessig | Talks at Google](../01_talks/1a05fb1313_republic-lost-lawrence-lessig-talks-at-google.md) [32:27]).
Lessig also says he does not know whether people can retake power ([Republic, Lost | Lawrence Lessig | Talks at Google](../01_talks/1a05fb1313_republic-lost-lawrence-lessig-talks-at-google.md) [33:15]).

**Tension 4. Virtue or structure.**
[Republic, Lost | Lawrence Lessig | Talks at Google](../01_talks/1a05fb1313_republic-lost-lawrence-lessig-talks-at-google.md) [44:13] blames the passivity of decent people, and [Principles of Technology Leadership | Bryan Cantrill | Monktoberfest 2017](../01_talks/9a79dc2e94_principles-of-technology-leadership-bryan-cantrill-monktober.md) [16:22] says people copy what the leader does.
[Social Physics: How Good Ideas Spread | Sandy Pentland | Talks at Google](../01_talks/23e7306d8f_social-physics-how-good-ideas-spread-sandy-pentland-talks-at.md) [12:24] says an incentive set against social pressure fails.

> **Synthesis Note:** These views can both hold. A leader who lives the stated values is a strong tie that others copy, so Cantrill's point is a case of Pentland's mechanism. The cards do not test this link.

**Regime boundaries.**
- **Complicated:** [Replace Your Exploit-Ridden Firmware with Linux - Ronald Minnich, Google](../01_talks/fd8e231c5f_replace-your-exploit-ridden-firmware-with-linux-ronald-minni.md) [22:19] is the only talk rated Complicated. Stripping firmware works where source and a well-defined boot interface exist, and the same kernel ran on a tiny board and an OCP node. It stops where microcode loads before Linux ([Replace Your Exploit-Ridden Firmware with Linux - Ronald Minnich, Google](../01_talks/fd8e231c5f_replace-your-exploit-ridden-firmware-with-linux-ronald-minni.md) [29:31]) or where a vendor gives no source ([Replace Your Exploit-Ridden Firmware with Linux - Ronald Minnich, Google](../01_talks/fd8e231c5f_replace-your-exploit-ridden-firmware-with-linux-ronald-minni.md) [30:22]).
- **Complex, causal only in small groups:** Pentland says his results are causal in groups of about 100 and not known to be causal in big groups ([Social Physics: How Good Ideas Spread | Sandy Pentland | Talks at Google](../01_talks/23e7306d8f_social-physics-how-good-ideas-spread-sandy-pentland-talks-at.md) [50:18]). A link-design fix also decays: the echo chamber came back after about three to four days ([Social Physics: How Good Ideas Spread | Sandy Pentland | Talks at Google](../01_talks/23e7306d8f_social-physics-how-good-ideas-spread-sandy-pentland-talks-at.md) [25:32]).
- **Complex, depends on sparse flaws:** Geer's bug-market plan works only if vulnerabilities are sparse ([Cybersecurity as Realpolitik by Dan Geer presented at Black Hat USA 2014](../01_talks/3b92fecad4_cybersecurity-as-realpolitik-by-dan-geer-presented-at-black.md) [38:56]).
- **Complex, untested design:** The intent-based flow is a described mockup with no measured result (["The Hard Parts of Open Source" by Evan Czaplicki](../01_talks/a327da4180_the-hard-parts-of-open-source-by-evan-czaplicki.md) [46:32]).

**Broken binaries.**
- **Success or integrity.** [Principles of Technology Leadership | Bryan Cantrill | Monktoberfest 2017](../01_talks/9a79dc2e94_principles-of-technology-leadership-bryan-cantrill-monktober.md) [22:38] calls this choice a false dichotomy.
- **Content pricing or carrier protection.** Geer lets an ISP take one of two roles, responsible for content or a common carrier, so the trade-off is made explicit and exclusive ([Cybersecurity as Realpolitik by Dan Geer presented at Black Hat USA 2014](../01_talks/3b92fecad4_cybersecurity-as-realpolitik-by-dan-geer-presented-at-black.md) [24:08]).
- **Fewer authorities or more security.** Moxie argues fewer authorities worsens scaling and the missing property is trust agility ([DEF CON 19 - Moxie Marlinspike - SSL And The Future Of Authenticity](../01_talks/aefc10d130_def-con-19-moxie-marlinspike-ssl-and-the-future-of-authentic.md) [22:32]).
- **Simple for beginners or powerful for experts.** [Evan Czaplicki - Let's be mainstream! User focused design in Elm - Curry On](../01_talks/85425dbda8_evan-czaplicki-let-s-be-mainstream-user-focused-design-in-el.md) [38:44] says a feature added in year one shapes the culture, while the same feature in year 15 becomes an advanced feature.

> **Synthesis Note:** In each case the binary assumed one fixed structure. A design that changes the structure, such as exclusive roles, extra notaries or feature timing, makes the trade-off smaller. This is my reading, and the cards do not claim that every trade-off dissolves.

## Worked Example + Counterexample

**Worked example: a breached certificate authority.**

1. **Find the dependence (Axiom 1).** A site must be certified by an authority that every browser accepts, and about 650 organizations can sign ([DEF CON 19 - Moxie Marlinspike - SSL And The Future Of Authenticity](../01_talks/aefc10d130_def-con-19-moxie-marlinspike-ssl-and-the-future-of-authentic.md) [21:47]). The breached authority certified between a quarter and a fifth of the certificates on the internet ([DEF CON 19 - Moxie Marlinspike - SSL And The Future Of Authenticity](../01_talks/aefc10d130_def-con-19-moxie-marlinspike-ssl-and-the-future-of-authentic.md) [04:48]).
2. **Check the sanction (Axiom 2).** The authority suffered no business consequence ([DEF CON 19 - Moxie Marlinspike - SSL And The Future Of Authenticity](../01_talks/aefc10d130_def-con-19-moxie-marlinspike-ssl-and-the-future-of-authentic.md) [11:04]). Removal would break a large share of the internet ([DEF CON 19 - Moxie Marlinspike - SSL And The Future Of Authenticity](../01_talks/aefc10d130_def-con-19-moxie-marlinspike-ssl-and-the-future-of-authentic.md) [24:51]).
3. **Look for the unseen layer (Axiom 3).** Outsiders, not victims, find most breaches ([Cybersecurity as Realpolitik by Dan Geer presented at Black Hat USA 2014](../01_talks/3b92fecad4_cybersecurity-as-realpolitik-by-dan-geer-presented-at-black.md) [18:44]), so the operator may also lack the signal that would make it care.
4. **Name the lock-in (Axiom 5).** The trust decision is made once and cannot be revised without breaking sites ([DEF CON 19 - Moxie Marlinspike - SSL And The Future Of Authenticity](../01_talks/aefc10d130_def-con-19-moxie-marlinspike-ssl-and-the-future-of-authentic.md) [34:03]). The proposed fix lets the client ask many notaries and compare ([DEF CON 19 - Moxie Marlinspike - SSL And The Future Of Authenticity](../01_talks/aefc10d130_def-con-19-moxie-marlinspike-ssl-and-the-future-of-authentic.md) [35:36]), so removing one breaks nothing.
5. **Generalise (Axiom 5).** Geer states the policy form: bound dependence or invite common mode failure ([Cybersecurity as Realpolitik by Dan Geer presented at Black Hat USA 2014](../01_talks/3b92fecad4_cybersecurity-as-realpolitik-by-dan-geer-presented-at-black.md) [51:13]).
6. **Limit the claim (Axiom 6).** The notary work was in beta and needed support in four major browsers ([DEF CON 19 - Moxie Marlinspike - SSL And The Future Of Authenticity](../01_talks/aefc10d130_def-con-19-moxie-marlinspike-ssl-and-the-future-of-authentic.md) [43:20]). Adoption is Not established by these sources.

**Counterexample: firmware.**
The same reasoning says: add alternatives so no single part is fatal.
It fails here for three reasons the cards state.
The ME cannot be removed entirely, and removing its firmware may leave the node unable to turn on ([Replace Your Exploit-Ridden Firmware with Linux - Ronald Minnich, Google](../01_talks/fd8e231c5f_replace-your-exploit-ridden-firmware-with-linux-ronald-minni.md) [13:05]).
On AMD, the code that brings up DRAM will never be released ([Replace Your Exploit-Ridden Firmware with Linux - Ronald Minnich, Google](../01_talks/fd8e231c5f_replace-your-exploit-ridden-firmware-with-linux-ronald-minni.md) [10:45]).
Once SMM is enabled it cannot be turned off ([Replace Your Exploit-Ridden Firmware with Linux - Ronald Minnich, Google](../01_talks/fd8e231c5f_replace-your-exploit-ridden-firmware-with-linux-ronald-minni.md) [06:56]).

> **Synthesis Note:** A notary is a second witness the client can add at will. A boot chip has no second witness to add, so the answer is to shrink what the chip does, which is why the speaker strips and redirects instead of replacing. The distinction between addable and non-addable dependence is my reading of the two cards.

## Prediction & Applied Drills

**D1 (prediction).** A certificate authority is breached three times in two months. The browser vendors hold the power to delete it from their trust lists. Before you check the cards, predict what the authority loses and name the single fact about the browsers' own position that decides your answer.

**D2 (prediction).** A city pays each resident a small weekly sum to cut energy use. A second city gives the same budget to each resident's chosen buddy and pays the buddy when the resident improves. Predict which scheme gives the larger cut, what happens to each cut after the payments end, and what you would need to know to trust your prediction.

**D3 (applied).** Take a team you know that runs a shared vendor service, library or cloud account. List each component that sits below your own code with more privilege than your code. For each one, state who can read it, who can disable it, who finds out first when it fails, and what happens when its supplier abandons it. Then redesign the single worst dependence so it can be bounded or replaced.

**D4 (prediction).** A leader publishes a list of fourteen cultural values that include conviction without compromise, disagree and commit, and being right a lot. A new generation of employees inherits the list in a company with no inherited experience of its own. Predict which kind of behaviour the list will justify and what the leader would have to do for the list to guide anyone.

**D5 (applied).** Pick an online community, mailing list or pull request process you use. Write down its stated purpose, the replies its structure makes impossible, and the feedback options it offers. Redesign one flow so that a harmful reply is unreachable instead of discouraged, then say what evidence you would collect before trusting the redesign.

**D6 (prediction).** A startup with a new recruiting product tells you recruiters love it, and its pitch says the market is worth trillions. Predict which of the two claims an experienced questioner would test first, which number would count as evidence, and what harm comes from wiring in one use case too early.
