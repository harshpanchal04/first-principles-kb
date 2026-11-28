# Job pillar_05: write pillar chapter "Simplicity as fewer interactions: coupling and composition"

Pillar summary: Reason about complexity as interaction between parts, and about which design habits push complexity onto neighbours versus compose through data.
Prerequisite pillars: none (this is a starting pillar)
Pillars that build on this one: [State, time and agreement between replicas](03_state-time-and-consistency.md); [Software over time: compatibility, intent and evolvability](10_software-over-time.md)

You write a textbook chapter that builds first-principles understanding across several talks. The talk cards are already evidence-checked. Read every card listed below with the Read tool, in full. Use only what the cards say. Where you connect or infer beyond a card, mark it `> **Synthesis Note:** ...`.

## Talk cards (read all)
- [core] `kb/01_talks/4621c57359_simplicity-ain-t-easy-stuart-halloway.md` | link as `[Simplicity Ain't Easy - Stuart Halloway](../01_talks/4621c57359_simplicity-ain-t-easy-stuart-halloway.md)` | duration 50:01 | why in this pillar: Defines simple as not compound and shows complexity comes from interactions, not counts.
- [core] `kb/01_talks/4e69550e17_stuart-halloway-narcissistic-design.md` | link as `[Stuart Halloway - Narcissistic Design](../01_talks/4e69550e17_stuart-halloway-narcissistic-design.md)` | duration 37:15 | why in this pillar: Reads setters, APIs over data and DSLs as ways to make others depend on you.
- [core] `kb/01_talks/63b9fd99c3_elm-europe-2017-richard-feldman-scaling-elm-apps.md` | link as `[Elm Europe 2017 - Richard Feldman - Scaling Elm Apps](../01_talks/63b9fd99c3_elm-europe-2017-richard-feldman-scaling-elm-apps.md)` | duration 59:51 | why in this pillar: Shows narrowing what a function accepts, not splitting it into helpers, shrinks what you must hold in your head.
- [core] `kb/01_talks/0e9de94b69_computer-science-a-guide-for-the-perplexed-joe-armstrong-got.md` | link as `[Computer Science - A Guide for the Perplexed • Joe Armstrong • GOTO 2018](../01_talks/0e9de94b69_computer-science-a-guide-for-the-perplexed-joe-armstrong-got.md)` | duration 1:02:28 | why in this pillar: Argues the field has outgrown human understanding and must be cut to a few small understandable things.
- [supporting] `kb/01_talks/d1169a82d4_domain-modeling-made-functional-scott-wlaschin.md` | link as `[Domain Modeling Made Functional - Scott Wlaschin](../01_talks/d1169a82d4_domain-modeling-made-functional-scott-wlaschin.md)` | duration 51:40 | why in this pillar: Composes domain models from products and choices so rules live in the design.
- [supporting] `kb/01_talks/f2aeb9e9c5_four-solutions-to-a-trivial-problem-guy-steele-jr.md` | link as `[Four Solutions to a Trivial Problem - Guy Steele Jr.](../01_talks/f2aeb9e9c5_four-solutions-to-a-trivial-problem-guy-steele-jr.md)` | duration 1:01:47 | why in this pillar: Replaces accumulators with independent pieces combined by associative operators.

## Hard rules
1. Every major claim links to its talk card and carries a timestamp: `[Talk title](../01_talks/<file>.md) [MM:SS]`, link first, then the timestamp, using timestamps that appear in that card (ledger, mechanics or tables). Never exceed that talk's duration.
2. No outside facts. Write exactly "Not established by these sources" when the cards do not support something.
3. No placeholders, no TODO, no literal `[MM:SS]`.
4. Write files with the Write tool only, at the exact paths below, each in one call. Reply with one line naming the files written. A script (`04_verify.py --pillars`) checks the files on disk.

## File 1: `kb/02_pillars/05_simplicity-coupling-and-composition.md`
Start with `# 05 Simplicity as fewer interactions: coupling and composition`, then these H2 sections with exactly these headings:
1. `## Pillar System Map`: one Mermaid flowchart (```mermaid) of the pillar's causal structure, at least 4 edges and at most 14 nodes. Every node label and edge label in double quotes, no parentheses, quotes, colons or semicolons inside labels. One sentence below it saying how to read it.
2. `## Prerequisites & Learning Objectives`: which prerequisite pillars to finish first (use the links given above), then 4 to 6 learning objectives as "After this chapter you can ..." bullets.
3. `## Bedrock Axioms & Progressive Mental Architecture`: 4 to 6 numbered axioms, each stated precisely, then built up in order so each rests on the previous. Cite talks as in rule 1. Include at least 10 cited claims in the chapter overall, covering every core talk at least once.
4. `## Genuine Tensions, Regime Boundaries & Broken Binaries`: real disagreements between talks (who says what, with citations), the exact boundary conditions where each approach wins or fails (name the system regime: Clear, Complicated, Complex or Chaotic when the cards support it), and false trade-offs that a better design removes (mark your own reasoning as a Synthesis Note).
5. `## Worked Example + Counterexample`: one concrete worked example that applies several axioms step by step, then a counterexample where the same reasoning fails and why. Cite the cards for facts.
6. `## Prediction & Applied Drills`: 5 to 7 drills, each its own paragraph starting exactly `**D1 (prediction).**` or `**D2 (applied).**` and so on in order. Prediction drills ask what will happen before the learner knows. Applied drills ask the learner to inspect or redesign a real system. Drills never contain the answer.

At least 900 words of analysis. Clear prose, bold lead-ins where they help, no filler.

## File 2: `kb/retrieval/pillar_keys/05_key.md`
Answer keys, one block per drill, exactly this shape:

### D1
**Key points:**
- point one
- point two
**Common traps:**
- a typical wrong answer
**Sources:** `[Talk title](../01_talks/<file>.md) [MM:SS]` links that back the key points

Each block has at least 2 key points, at least 1 trap, and at least one linked source with a timestamp.
