#!/usr/bin/env python3.12
"""Pillar tooling. `check` validates the graphs. `plan` writes one chapter prompt per pillar."""
import json
import sys
from typing import Any, Dict, List, Set, Tuple

from common import DATA, KB, atomic_write, connect, now_utc, talk_paths
from spec import PILLAR_DRILLS, PILLAR_MIN_CITATIONS, PILLAR_MIN_WORDS, PILLAR_SECTIONS


def load_graphs() -> Tuple[Dict[str, Any], Dict[str, Any]]:
    return (json.loads((DATA / "concept_graph.json").read_text(encoding="utf-8")),
            json.loads((DATA / "prereq_graph.json").read_text(encoding="utf-8")))


def topological_order(nodes: List[str], edges: List[List[str]]) -> List[str]:
    """Kahn's algorithm, ties broken by pillar id. Raises ValueError on a cycle."""
    indegree = {n: 0 for n in nodes}
    for a, b in edges:
        indegree[b] += 1
    ready = sorted(n for n, d in indegree.items() if d == 0)
    order: List[str] = []
    while ready:
        node = ready.pop(0)
        order.append(node)
        for a, b in edges:
            if a == node:
                indegree[b] -= 1
                if indegree[b] == 0:
                    ready.append(b)
                    ready.sort()
    if len(order) != len(nodes):
        raise ValueError("prerequisite graph has a cycle")
    return order


def check(conn) -> List[str]:
    errors: List[str] = []
    concept, prereq = load_graphs()
    pillars = concept["pillars"]
    ids = [p["id"] for p in pillars]
    if not 8 <= len(pillars) <= 10:
        errors.append(f"{len(pillars)} pillars, need 8 to 10")
    if len(set(ids)) != len(ids):
        errors.append("duplicate pillar ids")
    passing = {r["talk_id"] for r in conn.execute("SELECT talk_id FROM extractions WHERE tier=1 AND status='qa_pass'")}
    linked: Dict[str, int] = {}
    for p in pillars:
        for field in ("id", "slug", "title", "summary"):
            if not p.get(field):
                errors.append(f"pillar {p.get('id')}: missing {field}")
        if len(p["talks"]) < 3:
            errors.append(f"pillar {p['id']}: only {len(p['talks'])} talks")
        for entry in p["talks"]:
            if entry["talk_id"] not in passing:
                errors.append(f"pillar {p['id']}: talk {entry['talk_id']} is not a passing Tier 1 card")
            if entry.get("role") not in ("core", "supporting"):
                errors.append(f"pillar {p['id']}: talk {entry['talk_id']} role must be core or supporting")
            linked[entry["talk_id"]] = linked.get(entry["talk_id"], 0) + 1
    for talk_id in sorted(passing - set(linked)):
        errors.append(f"talk {talk_id} is not linked to any pillar")
    if not any(n > 1 for n in linked.values()):
        errors.append("no talk appears in more than one pillar (the graph must be many-to-many)")
    if sorted(prereq["nodes"]) != sorted(ids):
        errors.append("prereq nodes differ from pillar ids")
    for a, b in prereq["edges"]:
        if a not in ids or b not in ids or a == b:
            errors.append(f"bad prereq edge {a}->{b}")
    try:
        topological_order(prereq["nodes"], prereq["edges"])
    except (ValueError, KeyError) as exc:
        errors.append(str(exc))
    return errors


def plan(conn) -> None:
    concept, prereq = load_graphs()
    by_id = {p["id"]: p for p in concept["pillars"]}
    stamp = now_utc()
    for pillar in concept["pillars"]:
        lines = []
        for entry in pillar["talks"]:
            row = conn.execute("SELECT talk_id,title,slug,duration_str,duration_sec FROM talks WHERE talk_id=?", (entry["talk_id"],)).fetchone()
            path = talk_paths(row["talk_id"], row["slug"], 1)["card"]
            lines.append(f"- [{entry['role']}] `{path.relative_to(KB.parent)}` | link as `[{row['title']}](../01_talks/{path.name})` | duration {row['duration_str']} | why in this pillar: {entry.get('why', '')}")
        prereqs = [by_id[a] for a, b in prereq["edges"] if b == pillar["id"]]
        successors = [by_id[b] for a, b in prereq["edges"] if a == pillar["id"]]
        chapter_name = f"{pillar['id']}_{pillar['slug']}.md"
        prereq_text = "; ".join(f"[{p['title']}]({p['id']}_{p['slug']}.md)" for p in prereqs) or "none (this is a starting pillar)"
        next_text = "; ".join(f"[{p['title']}]({p['id']}_{p['slug']}.md)" for p in successors) or "none"
        prompt = f"""# Job pillar_{pillar['id']}: write pillar chapter "{pillar['title']}"

Pillar summary: {pillar['summary']}
Prerequisite pillars: {prereq_text}
Pillars that build on this one: {next_text}

You write a textbook chapter that builds first-principles understanding across several talks. The talk cards are already evidence-checked. Read every card listed below with the Read tool, in full. Use only what the cards say. Where you connect or infer beyond a card, mark it `> **Synthesis Note:** ...`.

## Talk cards (read all)
{chr(10).join(lines)}

## Hard rules
1. Every major claim links to its talk card and carries a timestamp: `[Talk title](../01_talks/<file>.md) [MM:SS]`, link first, then the timestamp, using timestamps that appear in that card (ledger, mechanics or tables). Never exceed that talk's duration.
2. No outside facts. Write exactly "Not established by these sources" when the cards do not support something.
3. No placeholders, no TODO, no literal `[MM:SS]`.
4. Write files with the Write tool only, at the exact paths below, each in one call. Reply with one line naming the files written. A script (`04_verify.py --pillars`) checks the files on disk.

## File 1: `kb/02_pillars/{chapter_name}`
Start with `# {pillar['id']} {pillar['title']}`, then these H2 sections with exactly these headings:
1. `## Pillar System Map`: one Mermaid flowchart (```mermaid) of the pillar's causal structure, at least 4 edges and at most 14 nodes. Every node label and edge label in double quotes, no parentheses, quotes, colons or semicolons inside labels. One sentence below it saying how to read it.
2. `## Prerequisites & Learning Objectives`: which prerequisite pillars to finish first (use the links given above), then 4 to 6 learning objectives as "After this chapter you can ..." bullets.
3. `## Bedrock Axioms & Progressive Mental Architecture`: 4 to 6 numbered axioms, each stated precisely, then built up in order so each rests on the previous. Cite talks as in rule 1. Include at least {PILLAR_MIN_CITATIONS} cited claims in the chapter overall, covering every core talk at least once.
4. `## Genuine Tensions, Regime Boundaries & Broken Binaries`: real disagreements between talks (who says what, with citations), the exact boundary conditions where each approach wins or fails (name the system regime: Clear, Complicated, Complex or Chaotic when the cards support it), and false trade-offs that a better design removes (mark your own reasoning as a Synthesis Note).
5. `## Worked Example + Counterexample`: one concrete worked example that applies several axioms step by step, then a counterexample where the same reasoning fails and why. Cite the cards for facts.
6. `## Prediction & Applied Drills`: {PILLAR_DRILLS[0]} to {PILLAR_DRILLS[1]} drills, each its own paragraph starting exactly `**D1 (prediction).**` or `**D2 (applied).**` and so on in order. Prediction drills ask what will happen before the learner knows. Applied drills ask the learner to inspect or redesign a real system. Drills never contain the answer.

At least {PILLAR_MIN_WORDS} words of analysis. Clear prose, bold lead-ins where they help, no filler.

## File 2: `kb/retrieval/pillar_keys/{pillar['id']}_key.md`
Answer keys, one block per drill, exactly this shape:

### D1
**Key points:**
- point one
- point two
**Common traps:**
- a typical wrong answer
**Sources:** `[Talk title](../01_talks/<file>.md) [MM:SS]` links that back the key points

Each block has at least 2 key points, at least 1 trap, and at least one linked source with a timestamp.
"""
        atomic_write(DATA / "jobs" / f"pillar_{pillar['id']}.prompt.md", prompt)
        with conn:
            conn.execute("INSERT OR REPLACE INTO jobs VALUES (?,?,?,?,?,?,?)",
                         (f"pillar_{pillar['id']}", "pillar", "deep-extractor", json.dumps([e["talk_id"] for e in pillar["talks"]]), 0, "planned", stamp))
    print(f"planned {len(concept['pillars'])} pillar jobs")


if __name__ == "__main__":
    conn = connect()
    if len(sys.argv) > 1 and sys.argv[1] == "check":
        errs = check(conn)
        print("\n".join(errs) if errs else "graphs OK")
        sys.exit(1 if errs else 0)
    if len(sys.argv) > 1 and sys.argv[1] == "plan":
        plan(conn)
        sys.exit(0)
    print("usage: 06_pillars.py check|plan")
    sys.exit(2)
