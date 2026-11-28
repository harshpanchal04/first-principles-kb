#!/usr/bin/env python3.12
"""Generate kb/00_START_HERE.md from prereq_graph.json, concept_graph.json and the DB."""
import json
import importlib.util
from pathlib import Path
from common import DATA, KB, atomic_write, connect, talk_paths

spec = importlib.util.spec_from_file_location("pillars06", str(Path(__file__).with_name("06_pillars.py")))
pillars06 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pillars06)


def main() -> None:
    conn = connect()
    concept, prereq = pillars06.load_graphs()
    by_id = {p["id"]: p for p in concept["pillars"]}
    order = pillars06.topological_order(prereq["nodes"], prereq["edges"])
    lines = ["# Start here", "",
             "This knowledge base teaches first-principles thinking from evidence-checked talk cards.",
             "Every claim carries a `[MM:SS]` timestamp. In the web app each timestamp opens the video at that second.", "",
             "## Reading order", "",
             "Follow the pillars in this order. Each pillar needs the pillars before it that point to it.", ""]
    for step, pid in enumerate(order, 1):
        pillar = by_id[pid]
        needs = [a for a, b in prereq["edges"] if b == pid]
        lines.append(f"{step}. **[{pillar['title']}](02_pillars/{pid}_{pillar['slug']}.md)**: {pillar['summary']}")
        if needs:
            lines.append("   Needs: " + ", ".join(by_id[a]["title"] for a in needs) + ".")
        core = [e for e in pillar["talks"] if e["role"] == "core"]
        names = []
        for entry in core:
            row = conn.execute("SELECT talk_id,title,slug,duration_str FROM talks WHERE talk_id=?", (entry["talk_id"],)).fetchone()
            names.append(f"[{row['title']}](01_talks/{talk_paths(row['talk_id'], row['slug'], 1)['card'].name}) ({row['duration_str']})")
        lines.append("   Core talks: " + "; ".join(names))
    lines += ["", "## Weekly cadence", "",
              "Plan 4 to 5 hours a week. Move to the next pillar only when you can answer most of the current pillar's questions without the rubric.", "",
              "- **Day 1, read (60 to 90 min):** read one pillar chapter, then its core talk cards.",
              "- **Day 1, predict:** switch on Diagnose First. Guess the mechanism and the reality column before you reveal it.",
              "- **Day 2, recall (20 min):** answer the pillar's talk questions in the Active Recall drawer. Type the answer before the rubric unlocks. Grade yourself honestly.",
              "- **Day 3, apply (45 min):** do the pillar drills. Run the three See the Matrix questions on a real codebase, system or team you know.",
              "- **Day 4 to 6, review (10 to 15 min a day):** `python3.12 study.py review`. Spaced repetition returns cards after 1, 3, 7, 21 and 60 days.",
              "- **Day 7, external checks (30 min):**",
              "  - **Mentor check:** explain this week's pillar to someone more experienced and ask where it is wrong or missing. Write down the pushback.",
              "  - **Data check:** test one claim against data from a system you own (latency, incident history, a metric). Note where the claim held and where it broke.",
              "  - **Time check:** re-answer last month's questions cold. Anything you miss goes back into the review queue.", "",
              "## Watch these directly", "",
              "The transcript cannot show everything in these talks. Their cards list the exact timestamps to watch.", ""]
    rows = conn.execute("""SELECT t.talk_id,t.title,t.slug,t.duration_str,r.url FROM talks t JOIN extractions e ON e.talk_id=t.talk_id
                           JOIN recordings r ON r.rec_id=t.primary_rec_id WHERE t.tier=1 AND e.status='qa_pass' AND r.visual_dependency='high'
                           ORDER BY t.priority_score DESC""").fetchall()
    for row in rows:
        lines.append(f"- [{row['title']}](01_talks/{talk_paths(row['talk_id'], row['slug'], 1)['card'].name}) ({row['duration_str']}) [video]({row['url']}) `{row['talk_id']}`")
    if not rows:
        lines.append("No talks are flagged visual-high.")
    lines.append("")
    atomic_write(KB / "00_START_HERE.md", "\n".join(lines))
    print(f"START_HERE written: {len(order)} pillars, {len(rows)} direct-watch talks")


if __name__ == "__main__":
    main()
