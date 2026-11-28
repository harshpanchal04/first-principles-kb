# first-principles-kb

Evidence-checked, first-principles notes from 43 engineering, systems and policy talks, plus a study system built on them.

Live site: https://harshpanchal04.github.io/first-principles-kb/

## What is here

- `kb/01_talks/`: one card per talk. Each card has a thesis, a Mermaid map, an inversion table, mechanics, failure modes, three diagnostic questions and a ledger of verbatim quotes with timestamps.
- `kb/02_pillars/`: 10 pillar chapters that connect the talks, with drills. Answer keys are in `kb/retrieval/pillar_keys/`.
- `kb/03_synthesis/`: a principle library (16 principles) and cross-domain hypotheses (10, each labeled Demonstrated or Hypothesis).
- `kb/00_START_HERE.md`: the reading order, the weekly study cadence and the talks to watch directly.
- `kb/retrieval/`: 326 recall questions with rubrics.
- `docs/`: the static web app served by GitHub Pages.
- `scripts/`, `app.py`, `study.py`, `data/pipeline.db`: the pipeline that built it and the tools that use it.

## Use it

```
python3.12 app.py                       # web app at http://localhost:8765
python3.12 study.py review --new 10     # spaced-repetition review in the terminal
python3.12 app.py --build-static docs   # rebuild the GitHub Pages site
```

The app and `study.py` use only the Python standard library. Progress is saved in `data/mastery.db` (terminal) or in browser storage (Pages site). The Pages site has Export and Import buttons for progress.

## Pipeline

`scripts/01_parse.py` to `07_start_here.py` parse the video list, fetch captions, plan extraction jobs, verify every card against the transcript, and build the pillar and synthesis checks. `data/pipeline.db` is the record of every talk, job and QA result. `RESUME_PROMPT.md` has the exact steps to continue.

Transcript caches are not in this repo. To re-verify cards, regenerate them with `python3.12 scripts/02_fetch.py --tier 1` (needs `yt-dlp` and `youtube-transcript-api`).

## Status

Tier 1 is complete: 43 talks, 10 pillars, 16 principles, 10 hypotheses. Two Tier 1 talks are not extracted: one was stopped by a safety classifier and one needs a manual identity check (see `data/blocked_talks.csv` and `data/needs_review.csv`). Tier 2 and Tier 3 are paused.

## Credit

All talks belong to their speakers. Each card links to the original video. The cards quote short passages for study.
