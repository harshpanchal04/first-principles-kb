# Job pillar_07: write pillar chapter "Immediate feedback between a change and its effect"

Pillar summary: Reason about how the delay and hiddenness between an action and its visible result limit creation, debugging and learning, and how tools remove them.
Prerequisite pillars: [How representation and contracts shape what you can reason about](06_representation-shapes-reasoning.md)
Pillars that build on this one: none

You write a textbook chapter that builds first-principles understanding across several talks. The talk cards are already evidence-checked. Read every card listed below with the Read tool, in full. Use only what the cards say. Where you connect or infer beyond a card, mark it `> **Synthesis Note:** ...`.

## Talk cards (read all)
- [core] `kb/01_talks/c5b0990088_bret-victor-inventing-on-principle.md` | link as `[Bret Victor - Inventing on Principle](../01_talks/c5b0990088_bret-victor-inventing-on-principle.md)` | duration 54:20 | why in this pillar: Argues creators need no delay and nothing hidden between a change and its visible effect.
- [core] `kb/01_talks/779662ec38_alto-system-project-dan-ingalls-demonstrates-smalltalk.md` | link as `[Alto System Project: Dan Ingalls demonstrates Smalltalk](../01_talks/779662ec38_alto-system-project-dan-ingalls-demonstrates-smalltalk.md)` | duration 2:08:02 | why in this pillar: Shows a live system with a one-to-two-second turnaround where compiling and debugging happen while it runs.
- [supporting] `kb/01_talks/24d403c263_cppcon-2019-matt-godbolt-compiler-explorer-behind-the-scenes.md` | link as `[CppCon 2019: Matt Godbolt “Compiler Explorer: Behind The Scenes”](../01_talks/24d403c263_cppcon-2019-matt-godbolt-compiler-explorer-behind-the-scenes.md)` | duration 1:00:21 | why in this pillar: A two-second shell loop that showed compiler output grew into a widely used service.
- [supporting] `kb/01_talks/dbc4c7e521_autonomous-testing-and-the-future-of-software-development-wi.md` | link as `[Autonomous Testing and the Future of Software Development - Will Wilson](../01_talks/dbc4c7e521_autonomous-testing-and-the-future-of-software-development-wi.md)` | duration 32:02 | why in this pillar: Frames testing as shrinking the delay between causing a bug and fixing it.
- [supporting] `kb/01_talks/605919292f_a-conversation-with-stewart-brand-devcon4.md` | link as `[A Conversation with Stewart Brand (Devcon4)](../01_talks/605919292f_a-conversation-with-stewart-brand-devcon4.md)` | duration 50:34 | why in this pillar: Argues tools that give agency and get adapted locally move faster than changing human nature.
- [supporting] `kb/01_talks/85425dbda8_evan-czaplicki-let-s-be-mainstream-user-focused-design-in-el.md` | link as `[Evan Czaplicki - Let's be mainstream! User focused design in Elm - Curry On](../01_talks/85425dbda8_evan-czaplicki-let-s-be-mainstream-user-focused-design-in-el.md)` | duration 58:23 | why in this pillar: Argues for gradual learning where users use a pattern before they learn its name.

## Hard rules
1. Every major claim links to its talk card and carries a timestamp: `[Talk title](../01_talks/<file>.md) [MM:SS]`, link first, then the timestamp, using timestamps that appear in that card (ledger, mechanics or tables). Never exceed that talk's duration.
2. No outside facts. Write exactly "Not established by these sources" when the cards do not support something.
3. No placeholders, no TODO, no literal `[MM:SS]`.
4. Write files with the Write tool only, at the exact paths below, each in one call. Reply with one line naming the files written. A script (`04_verify.py --pillars`) checks the files on disk.

## File 1: `kb/02_pillars/07_immediate-feedback-for-creators.md`
Start with `# 07 Immediate feedback between a change and its effect`, then these H2 sections with exactly these headings:
1. `## Pillar System Map`: one Mermaid flowchart (```mermaid) of the pillar's causal structure, at least 4 edges and at most 14 nodes. Every node label and edge label in double quotes, no parentheses, quotes, colons or semicolons inside labels. One sentence below it saying how to read it.
2. `## Prerequisites & Learning Objectives`: which prerequisite pillars to finish first (use the links given above), then 4 to 6 learning objectives as "After this chapter you can ..." bullets.
3. `## Bedrock Axioms & Progressive Mental Architecture`: 4 to 6 numbered axioms, each stated precisely, then built up in order so each rests on the previous. Cite talks as in rule 1. Include at least 10 cited claims in the chapter overall, covering every core talk at least once.
4. `## Genuine Tensions, Regime Boundaries & Broken Binaries`: real disagreements between talks (who says what, with citations), the exact boundary conditions where each approach wins or fails (name the system regime: Clear, Complicated, Complex or Chaotic when the cards support it), and false trade-offs that a better design removes (mark your own reasoning as a Synthesis Note).
5. `## Worked Example + Counterexample`: one concrete worked example that applies several axioms step by step, then a counterexample where the same reasoning fails and why. Cite the cards for facts.
6. `## Prediction & Applied Drills`: 5 to 7 drills, each its own paragraph starting exactly `**D1 (prediction).**` or `**D2 (applied).**` and so on in order. Prediction drills ask what will happen before the learner knows. Applied drills ask the learner to inspect or redesign a real system. Drills never contain the answer.

At least 900 words of analysis. Clear prose, bold lead-ins where they help, no filler.

## File 2: `kb/retrieval/pillar_keys/07_key.md`
Answer keys, one block per drill, exactly this shape:

### D1
**Key points:**
- point one
- point two
**Common traps:**
- a typical wrong answer
**Sources:** `[Talk title](../01_talks/<file>.md) [MM:SS]` links that back the key points

Each block has at least 2 key points, at least 1 trap, and at least one linked source with a timestamp.
