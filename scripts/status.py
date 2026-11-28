#!/usr/bin/env python3.12
"""Print pipeline state from data/pipeline.db (the single source of truth)."""
from common import connect

conn = connect()
print("Tier 1 extraction status:")
for row in conn.execute("""SELECT COALESCE(e.status,'no_extraction_row') s, count(*) n FROM talks t
                           LEFT JOIN extractions e ON e.talk_id=t.talk_id WHERE t.tier=1 GROUP BY 1 ORDER BY 2 DESC"""):
    print(f"  {row['s']:24} {row['n']}")
print("Tier 1 acquisition:")
for row in conn.execute("""SELECT r.identity_status i, r.fetch_status f, count(*) n FROM talks t JOIN recordings r ON r.rec_id=t.primary_rec_id
                           WHERE t.tier=1 GROUP BY 1,2"""):
    print(f"  identity={row['i']:13} fetch={row['f']:11} {row['n']}")
print("Jobs (t1_*):", [tuple(r) for r in conn.execute("SELECT status,count(*) FROM jobs WHERE job_id LIKE 't1_%' GROUP BY 1")])
stuck = conn.execute("SELECT job_id FROM jobs WHERE status='dispatched' AND job_id LIKE 't1_%' AND job_id NOT IN (SELECT job_id FROM extractions WHERE status='qa_pass')").fetchall()
print("Dispatched but not passed (verify these, or reset to planned if no card exists):", [r[0] for r in stuck])
print("Needs review:", [tuple(r) for r in conn.execute("SELECT t.talk_id, t.title FROM talks t JOIN recordings r ON r.rec_id=t.primary_rec_id WHERE t.tier=1 AND r.identity_status='needs_review'")])
runs = conn.execute("SELECT agent, count(*) n, sum(total_tokens) tok FROM agent_runs GROUP BY agent").fetchall()
print("Recorded agent runs:", [tuple(r) for r in runs])
