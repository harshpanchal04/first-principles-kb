# 08 Answer keys

### D1
**Key points:**
- Infrastructure scales sublinearly with an exponent near 0.85, so a doubling gives about 2 to the 0.85, roughly 1.8 times the road length (my arithmetic).
- Wages and other socioeconomic output scale with an exponent near 1.15, so a doubling gives about 2 to the 1.15, roughly 2.2 times the wages (my arithmetic).
- Per person infrastructure falls and per person output rises, so a larger city gains an economy of scale on infrastructure and a faster pace of life on output.
**Common traps:**
- Saying both quantities double, which assumes an exponent of exactly one.
- Applying the biological 3/4 exponent to wages. The 3/4 exponent belongs to metabolic rate against body mass.
**Sources:** `[Geoffrey West on COMPLEXITY](../01_talks/0cd6d23b58_geoffrey-west-on-complexity.md) [26:02]` `[Geoffrey West on COMPLEXITY](../01_talks/0cd6d23b58_geoffrey-west-on-complexity.md) [27:35]` `[Geoffrey West on COMPLEXITY](../01_talks/0cd6d23b58_geoffrey-west-on-complexity.md) [11:58]`

### D2
**Key points:**
- Energy and materials improve about 1.5 to 3 percent a year, so 20 years gives roughly 1.35 to 1.81 times (my arithmetic).
- A chip-like rate of one doubling every 2 years gives 1,024 times in 20 years (my arithmetic), so the gap is about three orders of magnitude.
- The error sits in the assumed improvement rate, which was measured in electronics and moved into a different domain.
**Common traps:**
- Saying the gap is small because "technology improves everywhere".
- Blaming demand or cost in the plan, when the input that is wrong is the yearly rate.
**Sources:** `[Václav Smil at Driva Climate Investment Meeting 2019](../01_talks/042978b843_vaclav-smil-at-driva-climate-investment-meeting-2019.md) [20:47]` `[Václav Smil at Driva Climate Investment Meeting 2019](../01_talks/042978b843_vaclav-smil-at-driva-climate-investment-meeting-2019.md) [20:00]` `[Autonomous Testing and the Future of Software Development - Will Wilson](../01_talks/dbc4c7e521_autonomous-testing-and-the-future-of-software-development-wi.md) [02:26]`

### D3
**Key points:**
- Design A needs at least 13 megabytes per process, so 10,000 processes need at least about 130,000 megabytes (my arithmetic on the card figure).
- Design B needs about 1 kilobyte per connection, so about 10,000 kilobytes, or about 10 megabytes (my arithmetic).
- In design B one uncaught exception takes the process down and all its connections with it. In design A only the one connection fails.
- A process also costs tens of milliseconds to start, while a connection starts in almost no measurable time.
**Common traps:**
- Counting only CPU and ignoring the memory floor per process.
- Saying design B is simply better. It trades isolation for cost, and domains are the proposed way to regain isolation, with unclear results.
**Sources:** `[Ryan Dahl - History of Node.js](../01_talks/34e720c7f6_ryan-dahl-history-of-node-js.md) [48:09]` `[Ryan Dahl - History of Node.js](../01_talks/34e720c7f6_ryan-dahl-history-of-node-js.md) [36:30]` `[Ryan Dahl - History of Node.js](../01_talks/34e720c7f6_ryan-dahl-history-of-node-js.md) [38:01]`

### D4
**Key points:**
- A good answer compares scaling per part and finds the one that scaled least, as Keller does with transistor count against memory latency.
- Keller's pattern is to spend the extra resource on hiding the lagging part, for example windows, predictors and caches around a latency that grew from one clock to hundreds.
- The check must be a measured number, such as the share of time the part is waited on before and after the redesign.
**Common traps:**
- Listing the fastest growing part as the bottleneck.
- Proposing a bigger cache without cost. Keller shows one more cycle for a bigger L1 cache gains 2% and loses 5% to 7% on latency.
**Sources:** `[Jim Keller: Moore’s Law is Not Dead](../01_talks/15fc271324_jim-keller-moores-law-is-not-dead.md) [32:42]` `[Jim Keller: Moore’s Law is Not Dead](../01_talks/15fc271324_jim-keller-moores-law-is-not-dead.md) [58:54]` `[Jim Keller: Moore’s Law is Not Dead](../01_talks/15fc271324_jim-keller-moores-law-is-not-dead.md) [29:33]`

### D5
**Key points:**
- Volume rose from about 0.2 to about 6 trillion passenger kilometres, about 30 times (my arithmetic).
- Energy per passenger kilometre fell by about 70 percent, so it is about 0.3 of the earlier value.
- Total energy is about 30 times 0.3, roughly 9 times higher, so the total rose (my arithmetic).
- The same shape appears in any system where a per-unit cost gain is smaller than the growth in units.
**Common traps:**
- Saying total energy fell because the unit efficiency improved.
- Subtracting percentages instead of multiplying the two factors.
**Sources:** `[Václav Smil at Driva Climate Investment Meeting 2019](../01_talks/042978b843_vaclav-smil-at-driva-climate-investment-meeting-2019.md) [36:15]`

### D6
**Key points:**
- A slope below one on the log log plot means bounded growth, and a slope above one means a finite time singularity unless a reset arrives.
- A fast rate for two years alone does not separate an early exponential from a cascade. Wilson says exponentials are easy in primitive technologies.
- The reset plan names an innovation before the limit, and West says each reset cycle is shorter than the last, so plan the next gap as shorter.
**Common traps:**
- Reading growth from a linear plot and calling it exponential.
- Planning one reset and assuming the same gap will repeat.
**Sources:** `[Geoffrey West on COMPLEXITY](../01_talks/0cd6d23b58_geoffrey-west-on-complexity.md) [31:29]` `[Geoffrey West on COMPLEXITY](../01_talks/0cd6d23b58_geoffrey-west-on-complexity.md) [36:10]` `[Autonomous Testing and the Future of Software Development - Will Wilson](../01_talks/dbc4c7e521_autonomous-testing-and-the-future-of-software-development-wi.md) [02:26]` `[Jim Keller: Moore’s Law is Not Dead](../01_talks/15fc271324_jim-keller-moores-law-is-not-dead.md) [13:14]`

### D7
**Key points:**
- Armstrong ranks the levers: an algorithm gives about 6 times, a language change about 50 times, and waiting for hardware about 1,000 per ten years.
- Knuth shows that one idea can remove six orders of magnitude, and a one-symbol change gave 50 times, so test for an idea before buying hardware.
- Hardware does not change a serial term such as a lock or a memory round trip, so find that term first. Dahl shows a lock that removing the top layer did not help.
**Common traps:**
- Choosing hardware by default because Armstrong ranks it first, without checking whether a serial term limits the job.
- Assuming a better algorithm is always worth about 6 times. Knuth's cases differ by orders of magnitude.
**Sources:** `[Joe Armstrong - Keynote: The Forgotten Ideas in Computer Science - Code BEAM SF 2018](../01_talks/13e23c7caf_joe-armstrong-keynote-the-forgotten-ideas-in-computer-scienc.md) [30:40]` `[Computer Science - A Guide for the Perplexed • Joe Armstrong • GOTO 2018](../01_talks/0e9de94b69_computer-science-a-guide-for-the-perplexed-joe-armstrong-got.md) [28:55]` `[Oral History of Donald Knuth Part 1](../01_talks/7d767c7a79_oral-history-of-donald-knuth-part-1.md) [185:01]` `[Oral History of Donald Knuth Part 1](../01_talks/7d767c7a79_oral-history-of-donald-knuth-part-1.md) [171:08]` `[Ryan Dahl - History of Node.js](../01_talks/34e720c7f6_ryan-dahl-history-of-node-js.md) [10:54]`
