# Office Hours at Startup School 2013 with Paul Graham and Sam Altman
**Speaker:** Paul Graham and Sam Altman (interviewers), with founders from a coding game, give00.com and Flexport | **Duration:** 29:08 | **URL:** https://www.youtube.com/watch?v=syoqjYLDs48 | **Captions:** auto-en | **Visual Dependency:** low | **Schema:** A | **System Regime:** Complex

> **Core Thesis:** In a few minutes of questioning, the interviewers test each founder's claims against real numbers, real users and real stories, and tell founders to stay empirical and not wire in an outcome too early.

## Visual Map (Parts -> Connections -> Pattern)
```mermaid
flowchart TD
    A["Founder gives a short pitch"] -->|"interviewer probes"| B["Probe lands on the weakest assumption"]
    B -->|"forces"| C["Founder answers with a number or a story"]
    C --> D["Gap shows between claim and evidence"]
    D -->|"advice"| E["Run the cheap real test"]
    E -->|"feeds back"| A
    D --> F["Stay empirical and do not wire in an outcome"]
```

| Conventional Assumption | First-Principles Reality | Concrete Story / Proof Anchor |
| :--- | :--- | :--- |
| A launch is the end of preparation, and success is a good problem. | Success without capacity looks like failure. Users saw 404 errors, and the team had to restart the server by hand. | The coding game was posted to Reddit, maxed out the server at 15,000 people, and was not built to add servers [04:42] |
| The builder knows what a beginner finds easy. | A builder with some technical background assumed knowledge that the real users did not have. | Beta users with no programming background could not complete a for loop line, so formal notation was the biggest obstacle [03:55] |
| A recruiter saying yes means the business model is proven. | Recruiter talk is cheap. The model is only validated by placements. | One Y cominator company, as heard, reported 50 placements in six months, and the founders admitted the model was yet to be validated [08:30] |
| A big market number makes a pitch stronger. | A number that is too big makes investors stop believing the pitch. | Flexport gave a 2.3 trillion dollar logistics figure and was told that really big markets are bad for startups [27:48] |
| Pick the best use case early and build for it. | The use case should grow on its own. Wiring in an outcome too early can bind the product to the wrong one. | Babies learning to walk and unicycling look different, and the advice was to be empirical and let it grow [18:31] |

## Core Mechanics & Invariants
The talk is three office-hours sessions in a row. The format is the mechanism. Each session is a short, fast interrogation, and the same loop repeats.

- **Probe loop:** The interviewer asks what the product is, whether it has launched, and how the founder started. Each answer is followed by a question on the weakest point: how do you win, how many users, how will you make money. [00:07]
- **Time box as a forcing function:** A session is cut off with "You're out of time", and the founders are then told it was the real interview and that they are in the next batch. The short, fast format worked as the test. [09:16]
- **Founder-market evidence 1, the game:** The first startup taught Chinese characters, and customers said they used it because it was like a game. The founders then asked what would happen if they made a game on purpose. [02:23]
- **Levels as forced learning:** The design idea is that a level can require a skill. A level may limit run speed, force recursion, or allow only some methods, such as passing an anonymous function. Harder levels work because players have a reason to finish them. [03:09]
- **Beta numbers, game:** About 15,000 people reached the server and the team saw 200 concurrent users at most, but nobody could measure it because people got 404 errors. About 20 people asked when the code would be on GitHub. [05:27]
- **Content throughput:** The team had just finished a level editor, and the goal was three levels a week. Players had beaten all levels, so content was the bottleneck. [06:58]
- **Beta numbers, give00.com:** The idea is to choose a skill and share a video of progress each day. There were 50 invite-only beta users and about 4,300 on a waiting list. [10:52]
- **Engagement numbers:** About a thousand views a day, and between 20 and 30 of the 50 users returned each day. Clips are capped at 10 seconds. [13:09]
- **Retention numbers:** An average of around 18 videos per user, and the best user reached day 85 as a beatboxer. The goal is 100 days. [17:45]
- **Flexport unit economics:** A broker charges between 100 and 300 dollars per shipment, regardless of value, and 30 million shipments enter the US each year. Flexport planned to charge 100 dollars per clearance with about 75% gross margin. [26:14]
- **Flexport data advantage:** The founder had cleared about a thousand containers over the years and had collected 300 million shipping manifests, so he had every importer in a database. [24:40]
- **Why no startup did it earlier:** The license is hard to get, and until 2007 a shipment could only clear at the local port. [23:53]

> **Extractor Note:** The auto-captions do not label who speaks. The attribution to "the interviewers" is an inference from the question and answer pattern. Only one line names Sam, and one hypothetical uses Paul Graham's name.

> **Extractor Note:** "Y cominator" is quoted as heard. It is probably a caption error for a company name, but the transcript does not confirm it. "give00.com" is also garbled, and the later text says "made with 100" and "100 day challenges".

## Failure Modes, Incentives & Boundary Conditions
- **No elastic capacity:** The game was not architected to add servers, because the team did not expect that much traffic. They had posted to one Reddit thread, and the result was the "hug of death". The failure appears at the exact moment of most attention. [04:42]
- **Unplanned timing:** The launch happened a day before the office hours. The founders said it was a coincidence, and it meant they had no time to prepare while the server was under load for 24 hours. [00:53]
- **Wrong baseline for the audience:** Starting at a for loop assumed prior knowledge. Users with no background could not complete a line of code. [03:55]
- **Fantasy art versus understanding:** Game designers said to make robots, because people find code control of a robot natural, and a spell adds fantasy that is harder to understand. The art was hard to change. A choice that is cheap to make early became expensive later. [06:58]
- **Unvalidated model:** The recruitment model rests on recruiters, who "famously say all sorts of crazy stuff". The founders agreed that it was yet to be validated. [08:30]
- **Untested sharing channel:** give00.com had a closed beta, so nobody could share. The interviewers said the test of whether people share clips on YouTube should have happened during the beta. The founder pointed to one video with 3 million views as the test. [13:55]
- **Narrow use case:** The founder liked struggle stories, but the interviewers noted that a startup founder would probably not use the system. The most likely popular uses were dance and children. [15:27]
- **Too early optimization:** The advice was not to overoptimize too early, to be empirical, and not to wire in an outcome. [18:31]
- **Regulatory gate and external delay:** A government shutdown stopped the first clearance because the person who onboards a new broker was furloughed. The first clearance was then planned for November. [25:29]
- **Oversized market claim:** A too big number makes investors disbelieve the pitch. The founder's own model was 30 million dollars profit at 1% share. [27:48]
- **Sales scale:** An army of sales people is possible, but the founder said the last one was not fun to manage. [28:34]

> **Extractor Note:** The talk does not give the outcome of any company after the session. Statements about what happened later are Not established by this source.

## See the Matrix (3 Questions to Ask in the Wild)
1. Which assumption in this system has only been checked by someone who agrees with it, such as a friendly recruiter, a builder, or a single viral video?
2. If traffic or load grew by a large factor in one day, can this system add capacity, or does it fail with errors at the moment it gets the most attention?
3. Is there a number from a real user or real cohort, such as return rate, videos per user or placements, that supports the claim, or only a big market figure?

<details>
<summary><strong>Timestamped Evidence Ledger (Click to expand)</strong></summary>

| # | Time | Claim | Verbatim Transcript Snippet |
| :--- | :--- | :--- | :--- |
| 1 | [00:53] | The launch overloaded the server, and teammates restarted it by hand. | "they're just um at the server terminal control seeing and restarting the server because it's under so much load" |
| 2 | [04:42] | The game was not built to scale out, and the traffic came from one Reddit post. | "We weren't architected that way. We We didn't think we get nearly this much traffic. We just posted it to Reddit." |
| 3 | [03:55] | The founders started the lessons at too high a level. | "we started out like you know writing for loops which were like oh well that's that's simple" |
| 4 | [08:30] | The recruiting model was not yet validated. | "Recruiters famously say all sorts of crazy stuff. Yeah, they do. So that's yet to be validated." |
| 5 | [09:16] | The short session was the real interview. | "you didn't realize that but that was your Y cominator interview. Um you're in the next batch." |
| 6 | [13:09] | Daily return was 20 to 30 of 50 users. | "roughly between 20 and 30 of our kind of small group of users are coming back to website every day" |
| 7 | [18:31] | The advice was to let the product find its use case. | "Like let it grow into whatever it's going to grow into. Maybe it'll end up being kids or the big thing or maybe not." |
| 8 | [23:53] | A rule limited software startups in customs brokerage until recently. | "it wasn't possible to clear a shipment except at your local port." |
| 9 | [27:48] | A too big market number hurts a pitch. | "You know, really big markets are bad for startups, not good." |

</details>
