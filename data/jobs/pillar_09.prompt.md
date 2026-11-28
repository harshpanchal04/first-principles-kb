# Job pillar_09: write pillar chapter "Incentives, dependence and social structure shape outcomes"

Pillar summary: Reason about how outcomes follow from who depends on whom, what sanctions are possible and how peer ties and choice architecture shape behaviour, rather than from individual virtue.
Prerequisite pillars: none (this is a starting pillar)
Pillars that build on this one: none

You write a textbook chapter that builds first-principles understanding across several talks. The talk cards are already evidence-checked. Read every card listed below with the Read tool, in full. Use only what the cards say. Where you connect or infer beyond a card, mark it `> **Synthesis Note:** ...`.

## Talk cards (read all)
- [core] `kb/01_talks/1a05fb1313_republic-lost-lawrence-lessig-talks-at-google.md` | link as `[Republic, Lost | Lawrence Lessig | Talks at Google](../01_talks/1a05fb1313_republic-lost-lawrence-lessig-talks-at-google.md)` | duration 57:19 | why in this pillar: Shows lawful dependence on funders bends policy without anyone breaking a law.
- [core] `kb/01_talks/aefc10d130_def-con-19-moxie-marlinspike-ssl-and-the-future-of-authentic.md` | link as `[DEF CON 19 - Moxie Marlinspike - SSL And The Future Of Authenticity](../01_talks/aefc10d130_def-con-19-moxie-marlinspike-ssl-and-the-future-of-authentic.md)` | duration 46:22 | why in this pillar: Shows a breached authority faces no sanction because dropping it breaks a large share of the internet.
- [core] `kb/01_talks/3b92fecad4_cybersecurity-as-realpolitik-by-dan-geer-presented-at-black.md` | link as `[Cybersecurity as Realpolitik by Dan Geer presented at Black Hat USA 2014](../01_talks/3b92fecad4_cybersecurity-as-realpolitik-by-dan-geer-presented-at-black.md)` | duration 54:35 | why in this pillar: Argues policy must bound dependence and make liability and fallbacks real.
- [core] `kb/01_talks/fd8e231c5f_replace-your-exploit-ridden-firmware-with-linux-ronald-minni.md` | link as `[Replace Your Exploit-Ridden Firmware with Linux - Ronald Minnich, Google](../01_talks/fd8e231c5f_replace-your-exploit-ridden-firmware-with-linux-ronald-minni.md)` | duration 38:03 | why in this pillar: Shows proprietary kernels below Linux hold more privilege and vendor fixes do not reach deployed machines.
- [core] `kb/01_talks/23e7306d8f_social-physics-how-good-ideas-spread-sandy-pentland-talks-at.md` | link as `[Social Physics: How Good Ideas Spread | Sandy Pentland | Talks at Google](../01_talks/23e7306d8f_social-physics-how-good-ideas-spread-sandy-pentland-talks-at.md)` | duration 54:47 | why in this pillar: Shows behaviour changes through strong-tie peer reinforcement, so the lever is the pattern of links.
- [core] `kb/01_talks/a327da4180_the-hard-parts-of-open-source-by-evan-czaplicki.md` | link as `["The Hard Parts of Open Source" by Evan Czaplicki](../01_talks/a327da4180_the-hard-parts-of-open-source-by-evan-czaplicki.md)` | duration 47:16 | why in this pillar: Explains open source hurt as predictable from lineages and choice architecture, fixed by designing reachable states.
- [core] `kb/01_talks/9a79dc2e94_principles-of-technology-leadership-bryan-cantrill-monktober.md` | link as `[Principles of Technology Leadership | Bryan Cantrill | Monktoberfest 2017](../01_talks/9a79dc2e94_principles-of-technology-leadership-bryan-cantrill-monktober.md)` | duration 51:22 | why in this pillar: Separates principles from values and shows clever slogans and disregard of law produce harm.
- [core] `kb/01_talks/605919292f_a-conversation-with-stewart-brand-devcon4.md` | link as `[A Conversation with Stewart Brand (Devcon4)](../01_talks/605919292f_a-conversation-with-stewart-brand-devcon4.md)` | duration 50:34 | why in this pillar: Argues tools and local adaptation, not fixing human nature, produce durable change.
- [core] `kb/01_talks/85425dbda8_evan-czaplicki-let-s-be-mainstream-user-focused-design-in-el.md` | link as `[Evan Czaplicki - Let's be mainstream! User focused design in Elm - Curry On](../01_talks/85425dbda8_evan-czaplicki-let-s-be-mainstream-user-focused-design-in-el.md)` | duration 58:23 | why in this pillar: Explains low adoption of typed functional languages by audience, messaging and culture rather than idea quality.
- [supporting] `kb/01_talks/3cbdd23dbf_office-hours-at-startup-school-2013-with-paul-graham-and-sam.md` | link as `[Office Hours at Startup School 2013 with Paul Graham and Sam Altman](../01_talks/3cbdd23dbf_office-hours-at-startup-school-2013-with-paul-graham-and-sam.md)` | duration 29:08 | why in this pillar: Shows cheap signals such as recruiter interest do not validate a business model.

## Hard rules
1. Every major claim links to its talk card and carries a timestamp: `[Talk title](../01_talks/<file>.md) [MM:SS]`, link first, then the timestamp, using timestamps that appear in that card (ledger, mechanics or tables). Never exceed that talk's duration.
2. No outside facts. Write exactly "Not established by these sources" when the cards do not support something.
3. No placeholders, no TODO, no literal `[MM:SS]`.
4. Write files with the Write tool only, at the exact paths below, each in one call. Reply with one line naming the files written. A script (`04_verify.py --pillars`) checks the files on disk.

## File 1: `kb/02_pillars/09_incentives-dependence-and-social-structure.md`
Start with `# 09 Incentives, dependence and social structure shape outcomes`, then these H2 sections with exactly these headings:
1. `## Pillar System Map`: one Mermaid flowchart (```mermaid) of the pillar's causal structure, at least 4 edges and at most 14 nodes. Every node label and edge label in double quotes, no parentheses, quotes, colons or semicolons inside labels. One sentence below it saying how to read it.
2. `## Prerequisites & Learning Objectives`: which prerequisite pillars to finish first (use the links given above), then 4 to 6 learning objectives as "After this chapter you can ..." bullets.
3. `## Bedrock Axioms & Progressive Mental Architecture`: 4 to 6 numbered axioms, each stated precisely, then built up in order so each rests on the previous. Cite talks as in rule 1. Include at least 10 cited claims in the chapter overall, covering every core talk at least once.
4. `## Genuine Tensions, Regime Boundaries & Broken Binaries`: real disagreements between talks (who says what, with citations), the exact boundary conditions where each approach wins or fails (name the system regime: Clear, Complicated, Complex or Chaotic when the cards support it), and false trade-offs that a better design removes (mark your own reasoning as a Synthesis Note).
5. `## Worked Example + Counterexample`: one concrete worked example that applies several axioms step by step, then a counterexample where the same reasoning fails and why. Cite the cards for facts.
6. `## Prediction & Applied Drills`: 5 to 7 drills, each its own paragraph starting exactly `**D1 (prediction).**` or `**D2 (applied).**` and so on in order. Prediction drills ask what will happen before the learner knows. Applied drills ask the learner to inspect or redesign a real system. Drills never contain the answer.

At least 900 words of analysis. Clear prose, bold lead-ins where they help, no filler.

## File 2: `kb/retrieval/pillar_keys/09_key.md`
Answer keys, one block per drill, exactly this shape:

### D1
**Key points:**
- point one
- point two
**Common traps:**
- a typical wrong answer
**Sources:** `[Talk title](../01_talks/<file>.md) [MM:SS]` links that back the key points

Each block has at least 2 key points, at least 1 trap, and at least one linked source with a timestamp.
