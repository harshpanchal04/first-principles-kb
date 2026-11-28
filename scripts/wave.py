#!/usr/bin/env python3.12
"""Wave helper: mark the next N planned jobs as dispatched and print them."""
import sys
from common import connect

n = int(sys.argv[1]) if len(sys.argv) > 1 else 5
prefix = sys.argv[2] if len(sys.argv) > 2 else ""
conn = connect()
rows = conn.execute("SELECT job_id, agent FROM jobs WHERE status='planned' AND job_id LIKE ? ORDER BY job_id LIMIT ?", (prefix + "%", n)).fetchall()
with conn:
    for row in rows:
        conn.execute("UPDATE jobs SET status='dispatched' WHERE job_id=?", (row["job_id"],))
        conn.execute("UPDATE extractions SET status='dispatched' WHERE job_id=? AND status='planned'", (row["job_id"],))
print(",".join(r["job_id"] for r in rows))
remaining = conn.execute("SELECT count(*) FROM jobs WHERE status='planned' AND job_id LIKE ?", (prefix + "%",)).fetchone()[0]
print(f"remaining planned: {remaining}", file=sys.stderr)
