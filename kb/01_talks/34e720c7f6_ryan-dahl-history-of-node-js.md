# Ryan Dahl - History of Node.js
**Speaker:** Ryan Dahl | **Duration:** 1:03:41 | **URL:** https://www.youtube.com/watch?v=SAc0vQCC6UQ | **Captions:** auto-en | **Visual Dependency:** low | **Schema:** B | **System Regime:** Complicated

> **Core Thesis:** Node came from seeing a web server as a way to answer requests, not a directory of files, then putting all I/O on one non-blocking thread in JavaScript, the one language with no blocking libraries to spoil the model.

## Visual Map (Parts -> Connections -> Pattern)
```mermaid
flowchart TD
    A["Rails request lock and Ruby interpreter lock"] -->|"causes"| B["One client served at a time"]
    B -->|"pushes the search toward"| C["Upload progress needs a server that replies on events"]
    C -->|"favors"| D["Non blocking single thread design"]
    D -->|"needs a language with no blocking libraries"| E["JavaScript on V8"]
    E --> F["Node and the 400 line IRC demo"]
    F -->|"exposes"| G["One uncaught exception kills every connection"]
    G -->|"motivates"| H["Domains as cheap teardown groups"]
    H -->|"feeds back"| D
```

| Conventional Assumption | First-Principles Reality | Concrete Story / Proof Anchor |
| :--- | :--- | :--- |
| A web server is a directory of files that Apache maps by file extension. | A web server is a way to respond to requests. Serving a file is a separate job that reads the disk and sends the bytes. | Mongrel made a server a library you could throw together, which changed how Dahl thought about servers. [08:35] |
| Rails is slow because of bad code, so better Rails code or a rewrite like Merb fixes it. | The limit sits deeper: a lock around every request, and under that a lock inside the Ruby interpreter. Removing the top lock bought nothing. | Merb removed the per-request lock, yet Ruby threads still ran one thing at a time. [10:54] |
| A language that is nicer to write, such as Ruby, is worth a little speed. | Each line of Ruby moved into C made the server about 5% faster, so the language was the bottleneck. | The half C, half Ruby web server named "e" in the captions, where every Ruby line cost about 5%. [17:53] |
| A young, bare language is a weakness for server work. | Having no file, socket or server libraries was the advantage, because one blocking call breaks a non-blocking system. | V8 gave functions, math and arrays and nothing about sockets, files or the operating system. [23:24] |
| Fault tolerance is cheap: start a child process per request. | A node process costs tens of milliseconds and megabytes, while a connection costs about one kilobyte. | 43 milliseconds to start node, 13 megabytes at minimum, against 1 kilobyte per connection. [48:09] |

## Core Mechanics & Invariants
- **1. Premise, the server is a responder:** Before Mongrel a web server was a directory with a document root, where file extensions told Apache what to do. After Mongrel the server is "a way to respond to requests", and file serving is a separate step that loads the file from disk. [08:35]
- **2. Premise, concurrency cannot come from the interpreter:** Rails held a big lock per request, so it could handle exactly one concurrent client. Ruby has a lock around all of its threads, so removing the Rails lock did not help. The speaker says Ruby and Python do not get parallel execution. [10:09]
- **3. Evidence, upload progress as the forcing problem:** The DOM gives no data on how much of a file is uploaded. The original progress bars started the upload and sent small Ajax requests that asked how much had been uploaded, about every second. The server wrote the file to disk and the check read the file size. Dahl says Node stems primarily from this problem. [14:02]
- **4. Evidence, polling versus replying on events:** Long polling means the server does not return at once if the file has not grown enough. It replies when an event happens. Dahl wanted a server whose design fits this behavior, because a plain Ajax hit on Mongrel or Merb was heavy. [16:22]
- **5. Evidence, the language search:** Ruby plus C was too slow. Pure C found no users because it was too unfamiliar. He tried Python, Lua and Haskell as heard in the captions. The target stayed the same: go completely non-blocking and put everybody in a single thread, so no global interpreter lock matters. [20:14]
- **6. Axiom, one blocking call breaks everything:** In a non-blocking system a single blocking component breaks the whole system. This is why a language with no existing file, socket or server libraries was perfect: nothing in it could be written wrong. [22:38]
- **7. Conclusion, JavaScript on V8 fits:** V8 was released in December 2008, and Google, Apple, Microsoft and Mozilla were in an arms race over JavaScript. The language already had anonymous functions and closures. [21:47]
- **8. Proof by demo:** At JSConf EU in November 2009, after six months of full time work, a 400 line JavaScript IRC server ran on a remote machine. About 300 people were in the room, and about 20 people chatted through it. [27:59]
- **9. Cost invariants:** A node process takes 40 milliseconds or more to start and at least 13 megabytes. A connection takes about one kilobyte and almost no measurable start time. A V8 context starts in about 1.5 milliseconds. Data between processes must be serialized, and V8 heaps are never shared. [49:42]
- **10. Central distinction, process, context and domain:** A process is heavy and meant to hold hundreds of connections, one per core. A domain groups the connection, its timers and its database calls, and the key property is that you can tear all of them down together. [38:01]

> **Extractor Note:** The captions garble several names: "Merk" and "MB" most likely refer to the Rails speedup project Dahl names near [05:28], "joyan" is heard where the company is meant, "ycats guy" and "Zed sha" are heard as written, and "ithon" is heard before Lua. The year in "January of of of 200" at [21:01] is cut off in the captions, and the speaker then refers to 2008. This card quotes the terms as heard.

## Failure Modes, Incentives & Boundary Conditions
- **Single failure domain:** One unhandled exception takes the process down and all its connections with it. The speaker's example is a movie upload server that has tens of uploads per process, often an hour long each. He says the bug is in the user's code, but losing about 20 uploads is the problem. [36:30]
- **Where the model breaks, synchronous work:** For batch scripts that do one thing after another, callbacks become painful. He says Node does not address that space, because the goal is writing network servers easily. [40:22]
- **Debugging loses the stack:** In threaded programs a stack shows where you were. In Node each callback returns to the event loop, so that history is gone. The built-in command line debugger was described as crappy, and he wanted to expose the V8 profiler and heap snapshot diffs. [42:41]
- **Process isolation is too expensive per request:** A child process costs about 30 milliseconds in one answer and 43 milliseconds in another. For a server that answers in under a millisecond, that is too heavy. Thousands of processes also strain the scheduler. [47:21]
- **Context isolation is still costly:** A V8 context at 1.5 milliseconds would add 200% to a sub-millisecond response. Domains are the cheapest option and can share objects, but the speaker calls them a new idea with unclear results. [49:42]
- **Funding incentive:** Companies offered 20% time, or wanted the work to become their product. Joyent offered full time work on Node, with hosting or its data center software as their business. Dahl moved to San Francisco, and by the talk five people worked on node core full time. [31:04]
- **Maturity risk:** Complaints named were an unclear module layout, segfaults, bugs, and less stability than Java. The speaker says the project is only two years old and expects it to improve. [41:53]
- **Cost of extra layers:** He does not use CoffeeScript in this stage because it adds complexity, and debugging gives wrong line numbers. His advice is to avoid adding instability to an already unstable stack. [58:09]
- **Erlang as the better fault boundary:** He says Erlang is superior here because it has cheap ways to sanction off parts of a server. [43:27]

## See the Matrix (3 Questions to Ask in the Wild)
1. Where in this system does one blocking call, whether a file read, a lock or a slow dependency, sit in a path that many other requests share?
2. When one unit of work fails, how many unrelated units of work fail with it, and what is the cheapest boundary that could contain the failure?
3. Is the real limit in the layer people keep tuning, or in a lower layer such as the runtime lock or the interpreter that the tuning never touches?

<details>
<summary><strong>Timestamped Evidence Ledger (Click to expand)</strong></summary>

| # | Time | Claim | Verbatim Transcript Snippet |
| :--- | :--- | :--- | :--- |
| 1 | [09:22] | Rails locked the whole server for each request. | "for every request coming into the server they did a big lock" |
| 2 | [10:09] | Ruby runs one thing at a time, so threads did not help. | "in the end Ruby actually is a single threaded program it is it it can only one run one thing at a time" |
| 3 | [14:02] | Early progress bars polled the server with small Ajax requests. | "you would start the upload but at the same time you would make little Ajax requests to the web" |
| 4 | [20:14] | The core design idea was one non-blocking thread. | "what if we could go completely non-blocking what if we could put everybody into a single thread" |
| 5 | [22:38] | One blocking call breaks a non-blocking system. | "as soon as you introduce a a a single blocking component it the whole the whole system's screw" |
| 6 | [22:38] | JavaScript helped because nobody had used it on the server. | "nobody used it it didn't didn't have any preconceived notions of what it meant to be a server side pram" |
| 7 | [27:59] | The demo IRC server was 400 lines of JavaScript. | "I put up the code and it's 400 lines of of JavaScript" |
| 8 | [38:01] | A domain can tear down all its grouped work. | "the key property of the domain is that you can tear it all down you can say all right" |
| 9 | [48:09] | A node process has a memory floor. | "they take 13 megabytes of memory initially at minimum" |
| 10 | [48:09] | A connection costs far less than a process. | "unlike a connection in node which takes one kilobyte of memory and starts in in you know almost zero zero measurable time" |

</details>
