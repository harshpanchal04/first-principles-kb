# Job pilot_fast_batch001_r1: Tier 3 archive briefs, 2 talks (fast-extractor)

Task: for each talk below, read its transcript parts in order, then write one archive brief of 150 to 250 words (hard limits: 120 to 400 words outside Provenance).
Process talks one at a time so details of one talk do not leak into another.

## Hard rules
1. Use only the transcript parts listed below. Do not use outside knowledge for any claim. If the talk does not support a section, write exactly: Not established by this source.
2. Timestamps: write `[MM:SS]` as in the transcript anchors, for example `[04:15]`, where MM is total minutes (a talk at 1 h 5 min is `[65:00]`). Use only anchors that appear in the transcript, or an anchor plus the seconds you can place from reading. Never exceed the talk duration.
3. Every item under Mechanisms ends with at least one `[MM:SS]` anchor.
4. Preserve exact equations, data structures, real numbers, product names, historical bugs and dates the speaker gives.
5. Captions are auto-generated unless the Caption Type says manual. Names and jargon may be mis-transcribed. If a term looks wrong, quote it as heard and add an Extractor Note.
6. No placeholders: never write TODO, TBD, lorem, XX:XX, angle-bracket fillers, or a literal `[MM:SS]`.
7. Write files with the Write tool only, at the exact paths given. Write complete files in one call each. Do not create other files, except the working notes named below if any.
8. When done, reply with one line: the job id and the list of files written. A deterministic checker (`scripts/04_verify.py`) will read the files from disk; your reply is not accepted as proof.

Template for each brief (replace the angle-bracket parts; keep headings exactly). The Mechanisms list has 3 to 5 numbered items.
If a talk has too little spoken content to support Mechanisms, write one item: `1. Not established by this source`.

```markdown
# {title}

## Provenance
- **Talk ID:** `{talk_id}`
- **Speaker:** <speaker names from the title or transcript, or Not established by this source>
- **Verified URL:** {url}
- **Duration:** {duration}
- **Caption Type:** {caption type}
- **Visual Flag:** {visual flag}
- **Model ID:** claude-haiku-5-5
- **Tier:** 3

## Thesis
<one sentence, 12 to 40 words>

## Mechanisms
1. <mechanism in one or two sentences, with exact numbers or names> [04:15]
2. <...> [12:40]
3. <...> [23:05]

## Tags
`tag-one`, `tag-two`, `tag-three`

## Promotion Criteria
<one or two sentences: what would justify promoting this talk to Tier 2, and what is still unproven>
```

## Talks
### Talk `847ed1b6e0`: 36C3 - BahnMining - Pünktlichkeit ist eine Zier - english translation
- Duration 1:01:50, captions auto-en, visual flag low, URL https://www.youtube.com/watch?v=AGCmPLWZKd8
- Transcript parts:
   1. `data/chunks/847ed1b6e0_p01.txt`
- Write the brief to `kb/01_archive/847ed1b6e0_36c3-bahnmining-punktlichkeit-ist-eine-zier-english-translat.md`
- Provenance values to copy exactly: Talk ID `847ed1b6e0`, Verified URL https://www.youtube.com/watch?v=AGCmPLWZKd8, Duration 1:01:50, Caption Type auto-en, Visual Flag low, Model ID claude-haiku-5-5, Tier 3. Fill only Speaker.

### Talk `e5771ceca5`: Rich Hickey rants about HttpServletRequest in 1080p: Death By Specificity from Clojure Made Simple
- Duration 4:57, captions auto-en, visual flag low, URL https://www.youtube.com/watch?v=aSEQfqNYNAc
- Transcript parts:
   1. `data/chunks/e5771ceca5_p01.txt`
- Write the brief to `kb/01_archive/e5771ceca5_rich-hickey-rants-about-httpservletrequest-in-1080p-death-by.md`
- Provenance values to copy exactly: Talk ID `e5771ceca5`, Verified URL https://www.youtube.com/watch?v=aSEQfqNYNAc, Duration 4:57, Caption Type auto-en, Visual Flag low, Model ID claude-haiku-5-5, Tier 3. Fill only Speaker.

