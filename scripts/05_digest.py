#!/usr/bin/env python3.12
"""Compact digest of every passing Tier 1 card, used to design the pillars."""
import re
from common import DATA, atomic_write, connect, talk_paths


def clip(text: str, n: int) -> str:
    text = " ".join(text.split())
    return text if len(text) <= n else text[: n - 3].rstrip() + "..."


def main() -> None:
    conn = connect()
    rows = conn.execute("""SELECT t.talk_id, t.title, t.slug, t.duration_str, e.schema_type FROM talks t
                           JOIN extractions e ON e.talk_id=t.talk_id WHERE t.tier=1 AND e.status='qa_pass'
                           ORDER BY t.talk_id""").fetchall()
    out = [f"# Tier 1 digest ({len(rows)} talks)", ""]
    for row in rows:
        text = talk_paths(row["talk_id"], row["slug"], 1)["card"].read_text(encoding="utf-8")
        header = next((ln for ln in text.splitlines() if ln.startswith("**Speaker:**")), "")
        fields = {m.group(1): m.group(2).strip() for m in re.finditer(r"\*\*([^*:]+):\*\*\s*([^|]*?)\s*(?=\||$)", header)}
        thesis = re.search(r"^> \*\*Core Thesis:\*\*\s*(.+)$", text, flags=re.M)
        out.append(f"## {row['talk_id']} | {row['title']}")
        out.append(f"{fields.get('Speaker', '')} | {row['duration_str']} | schema {row['schema_type']} | regime {fields.get('System Regime', '')} | visual {fields.get('Visual Dependency', '')}")
        out.append(f"Thesis: {re.sub(r' \\[\\d+:\\d{2}\\]', '', thesis.group(1)) if thesis else ''}")
        in_table = False
        for ln in text.splitlines():
            cells = [c.strip() for c in ln.strip().strip("|").split("|")] if ln.strip().startswith("|") else []
            if cells and cells[0] == "Conventional Assumption":
                in_table = True
                continue
            if in_table:
                if not cells:
                    break
                if set("".join(cells)) <= set("-: "):
                    continue
                out.append(f"- X: {clip(cells[0], 130)} -> {clip(cells[1], 170)}")
        out.append("")
    atomic_write(DATA / "work" / "tier1_digest.md", "\n".join(out))
    print(f"digest: {len(rows)} talks -> data/work/tier1_digest.md ({sum(len(x) for x in out) // 4} approx tokens)")


if __name__ == "__main__":
    main()
