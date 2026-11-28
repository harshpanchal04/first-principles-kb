# Rich Hickey rants about HttpServletRequest in 1080p: Death By Specificity from Clojure Made Simple

## Provenance
- **Talk ID:** `e5771ceca5`
- **Speaker:** Rich Hickey (named in the title)
- **Verified URL:** https://www.youtube.com/watch?v=aSEQfqNYNAc
- **Duration:** 4:57
- **Caption Type:** auto-en
- **Visual Flag:** low
- **Model ID:** claude-haiku-5-5
- **Tier:** 3

## Thesis
Hickey argues that every class with its own accessor vocabulary causes "death by specificity," and that representing HTTP requests as plain data would let existing functions work on them.

## Mechanisms
1. Each new class adds its own accessor names, so every object carries its own small language, which he says causes more code and more coupling. [00:01]
2. The HttpServletRequest class contains several ad hoc map-like interfaces with different methods; he counts about four maps in the servlet request code. [01:38]
3. Code that uses a specific interface cannot be reused for another HTTP implementation, because the code is written for that one class and not for the data. [02:24]
4. Once a request is data, the existing functions for maps can manipulate it, and tests become easier to write. [03:58]
5. He states that a typical program has two to three orders of magnitude more classes than data-oriented code, and cites 100 to a couple hundred classes. [04:44]

## Tags
`clojure`, `data-oriented-design`, `java-servlet`, `coupling`

## Promotion Criteria
Promote to Tier 2 only with a worked example that rewrites a real servlet handler as plain data and measures the code size or coupling. The class-count ratio in item 5 is an informal figure from the talk and is not verified.
