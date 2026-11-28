# CppCon 2019: Matt Godbolt “Compiler Explorer: Behind The Scenes”
**Speaker:** Matt Godbolt | **Duration:** 1:00:21 | **URL:** https://www.youtube.com/watch?v=kIoZDUd5DKw | **Captions:** auto-en | **Visual Dependency:** low | **Schema:** A | **System Regime:** Multi-regime

> **Core Thesis:** A two-second shell loop that showed compiler output grew into a public service of 400 plus compilers run by volunteers, and its worst outages came from hidden state and missing monitoring in cheap infrastructure, not from the compilers. [37:58]

## Visual Map (Parts -> Connections -> Pattern)
```mermaid
flowchart TD
    A["Assumption that compilers are slow"] -->|"tested by"| B["Watch loop every two seconds"]
    B -->|"became"| C["GCC Explorer web page"]
    C -->|"grew into"| D["Many languages and compilers"]
    D -->|"needs"| E["250 GB of compiler binaries"]
    E -->|"forces"| F["Shared network drive"]
    F -->|"hidden limits cause"| G["Outages"]
    G -->|"lead to"| H["Monitoring and sandboxing"]
    H -->|"keeps alive"| C
```

| Conventional Assumption | First-Principles Reality | Concrete Story / Proof Anchor |
| :--- | :--- | :--- |
| A compiler is the slowest thing in the world, so you cannot experiment with small code. | A compiler is fast on a small snippet. Speed only drops when you add something like boost. | The first tool was a Unix watch command that re-ran the compiler every two seconds beside a tmux and vi split. [04:06] |
| Copy every compiler to every machine, or use small services like Amazon lambda. | More than 250 gigabytes of compiler binaries cannot be shipped to a new instance quickly, so the compilers sit on one shared network drive. | The speaker asks how long it takes to ship 250 gigabytes to a new instance to start it up. [39:30] |
| A configuration change that you reload and see working is a safe change. | An edge cache takes a long time to propagate, so the check passes on the edge nearest you while the rest of the world is broken. | The August 2018 CloudFront change was found broken 8 hours and 14 minutes later. [48:44] |
| If the system is up, the resource limits behind it are fine. | A resource can drain silently when nobody monitors it. | An operating system upgrade changed NFS cache defaults and used up about 2.2 terabits of credits in 10 days, with no monitoring. [50:14] |
| A compiler is a harmless tool, so only the code that runs needs a sandbox. | The compiler itself is an attack vector. | A clang crash printed the real path of a freshly built shared object in the temp directory, which made a plug-in attack plausible. [44:53] |

## Core Mechanics & Invariants
- **Origin loop:** In about 2011 or 2012, at a low-latency trading company, the speaker and a colleague used the Unix watch command to run the compiler with the new C++0x flag every two seconds. They piped it through c++filt to demangle names and filtered out assembler directives with grep. [03:19]
- **First version and growth:** The first web version was called GCC Explorer and had no colour link between input and assembly output, and only GCC compilers. [05:37]
- **Language unification:** By 2018 there were a dozen languages, each with its own domain name and Docker container. The speaker unified them under one site because the routing rules were becoming overwhelming. [08:45]
- **Microsoft compilers:** The site shells out to a separate Microsoft site that runs the official Microsoft compilers on Windows, and it proxies the results back. [09:33]
- **Execution only view:** The execution only view halves the requests to the site. Without it the site calls the compiler once for assembly output, then again to compile, link and run. [13:23]
- **LLVM mca columns:** For each instruction the tool shows micro operations, latency and reciprocal throughput. A reciprocal throughput of 0.25 means four such instructions can start on the same clock cycle. [23:24]
- **Timeline view:** In the timeline view, time runs left to right and instructions run top to bottom. An instruction waits when it needs a result that is not ready, such as the compare that waits for the add. [26:29]
- **Loop dependency check:** The speaker asked if one vector add depends on the previous one. The timeline showed the next vector add starting one cycle after the first, so there was no dependency. [27:15]
- **Request path:** A request goes to CloudFront, an edge cache for static data, then to a load balancer, then to production nodes. Production runs between two and seven nodes, and the site has never reached seven. A staging site and a beta site sit beside production. [37:12]
- **Traffic numbers:** The biggest week was 1.177 million compiles. That is roughly a million compiles a week, about one and a half a second at peak, plus 80,000 executions and 3,000 short URLs. [37:58]
- **Compiler retention:** The site has more than 400 compilers. The speaker has never retired one because a short link records which compiler built it. [38:45]
- **Release mechanism:** Continuous integration publishes a tarball to s3 as a candidate. Each node on start asks who it is and which version it should run, then downloads and unpacks that version. An update means setting the build number and restarting the instances. [41:03]
- **Rolling restart:** The restart slowly cycles the instances instead of turning them all off, so in theory there is no downtime. [41:50]
- **Hermetic builds:** Compilers are built in custom Docker containers. Building all the trunk compilers takes about four hours a day. [42:36]
- **Autoscaling rule:** The fleet adds instances while the CPU load average is above about 0.3. Each instance has two CPUs and runs two compilers at once. [58:41]

> **Extractor Note:** The captions give "Goudeau GL", "fire gel", "NS jail" and "Esso". I read them as the Google URL shortener, the Firejail sandbox, the nsjail sandbox and a shared object file. These readings are my inference from context.

## Failure Modes, Incentives & Boundary Conditions
- **Edge cache delay:** After the CloudFront change the speaker reloaded the site and it looked fine, because the edge nearest them had not updated. They went to bed and woke 8 hours and 14 minutes later to a site on fire. [48:44]
- **Unmonitored credit balance:** The compilers live on a network drive with a bandwidth credit budget. After the Ubuntu upgrade the NFS cache default changed, traffic spiked, and the credits ran out on the 17th. The speed then dropped to modem speeds. The speaker says there was no monitoring for this. [50:14]
- **Status page behind the failing service:** During an s3 outage the Amazon status page also depended on s3 and CloudFront cache, so it kept saying everything was fine. [51:00]
- **Kernel and systemd:** A kernel bug with a bind mount over an NFS drive made systemd fail at startup. The symptom was DNS resolution failing, with unknown host errors everywhere. [51:47]
- **Compiler as attack surface:** The speaker was told every two or three weeks that simple checks could be bypassed. Plug-ins can be injected into GCC and loaded as a shared object during the build. The earlier library path tricks were flawed from the start, so the move is to sandboxing of both the compilers and, more strictly, the user code. [44:53]
- **URL includes are limited:** The hash include with a URL is fetched in the user's browser, not on the server. This stops it being used as a denial of service vector, but it cannot resolve the includes that the fetched file needs. [31:04]
- **Weak scaling signal:** Load average is the speaker's own example of a poor scaling method. They would prefer a queue across all compilers and add workers when the queue grows, but say they are not good at that. [58:41]
- **Volunteer incentives:** The team fixes the things that are most interesting, so older bugs with odd circumstances stay open. The speaker names more than 400 open bugs, some of which are feature requests. [52:34]
- **Layout in the URL:** The shared URL stores the whole window layout, which suits a wide screen and translates badly to a thin portrait phone view. [54:05]
- **Tool limits:** LLVM mca is far from perfect but a good starting point. The speaker also chose the exact GCC version for the bit count demo to make their point. [19:34]
- **Cost of managed builds:** A quote for Amazon's own CI service was four times more expensive than starting an instance and running make. [43:22]

## See the Matrix (3 Questions to Ask in the Wild)
1. Which shared resource in this system has a quota, credit balance or burst budget, and who gets an alert before it runs out?
2. After a configuration change, do we check from many places that the change has reached every layer, or only from the machine nearest the person who made it?
3. If a user supplied tool, such as a compiler or a build script, runs on our servers, what stops it from reading files that it should not read?

<details>
<summary><strong>Timestamped Evidence Ledger (Click to expand)</strong></summary>

| # | Time | Claim | Verbatim Transcript Snippet |
| :--- | :--- | :--- | :--- |
| 1 | [03:19] | The first tool re-ran the compiler on a timer and redrew the screen. | "just runs the command that it's passed in the quotes every two seconds and just keeps replacing the screen with the results of it" |
| 2 | [20:20] | GCC zeroes a register before popcount because of a CPU false dependency. | "have a false dependency they think that the population count instruction needs the previous value of EAX before it can start running" |
| 3 | [26:29] | In the timeline view the compare is stalled until the add finishes. | "the comparison was stalled because it needs the result of the add" |
| 4 | [41:03] | A node picks its version at start through a pointer, not through a push. | "effectively a pointer that says when a node starts up it says Who am I what version should I run" |
| 5 | [39:30] | Shipping 250 gigabytes of compilers to a new instance is too slow. | "how long do you think it takes to ship 250 gigabytes to a new instance to start it up it's a long long time" |
| 6 | [43:22] | A managed CI service quote was far above a plain instance. | "it's four times more expensive than just firing up an instance and running make myself" |
| 7 | [44:53] | A compiler crash dump leaked a path that helped an attack. | "in the error dump of clang crashing it it printed out the real path of where we had put it in slash temp" |
| 8 | [50:14] | The bandwidth credit balance was used up in 10 days. | "it took 10 days for us to chew through our enormous bank balance" |
| 9 | [58:41] | Autoscaling uses only the average CPU load across the fleet. | "we measure just the load average of the CPUs across the fleet and once it goes above like 0.3" |

</details>
