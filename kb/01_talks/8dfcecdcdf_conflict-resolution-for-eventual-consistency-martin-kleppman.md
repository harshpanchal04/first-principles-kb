# Conflict Resolution for Eventual Consistency • Martin Kleppmann • GOTO 2016
**Speaker:** Martin Kleppmann | **Duration:** 51:36 | **URL:** https://www.youtube.com/watch?v=yCcWpzY8dIA | **Captions:** manual-en | **Visual Dependency:** low | **Schema:** A | **System Regime:** Complex

> **Core Thesis:** Replicas that edit offline and sync asynchronously can converge without losing data if every element has a unique ID and merging is a deterministic function of IDs, but nested JSON merges still break schema expectations, and no one right merge exists.

## Visual Map (Parts -> Connections -> Pattern)
```mermaid
flowchart TD
    A["Concurrent edits on separate replicas"] -->|"forces"| B["Async propagation with no global order"]
    B --> C["Need convergence without data loss"]
    C -->|"answered by"| D["Unique ID per element"]
    D --> E["Insert after an ID and skip larger IDs"]
    E --> F["Tombstones keep deleted IDs"]
    F -->|"extends to"| G["Nested JSON maps and lists"]
    G -->|"exposes schema breakage"| C
```

| Conventional Assumption | First-Principles Reality | Concrete Story / Proof Anchor |
| :--- | :--- | :--- |
| Put everything on one central server and serialize updates, and conflicts disappear. | Serializing removes conflicts, but it costs offline use, adds a synchronous round trip per change, and creates a single point of failure. | Editing over SSH in Vim or Emacs pays a network round trip per letter, and people joke about GitHub going down [08:26] |
| Last writer wins is an acceptable way to get eventual consistency. | It picks a winner by timestamp and throws the other change away, so it breaks the no-data-loss requirement. | The Word document case where one person declares "my changes are newer" and ignores the other person's edits [16:06] |
| An edit can be described by an index, like insert at position four. | An index shifts when a concurrent insert lands earlier, so the message must be rewritten, which needs a transforming server. | Insert exclamation mark at position four must become position five after a concurrent insert of L at position three [26:59] |
| Deleting is the easy case. | A deleted ID must stay forever as a tombstone, because later operations use IDs as pointers into the list. | An insert arriving "after 503a" would have no place to go if 503a was forgotten [40:14] |
| If each field is merged by the same sensible rule, the merged object is sensible. | Per-field logic can yield an object that violates the implicit schema. | Delete a to do item on one side, set done to true on the other, and the merge leaves done true with no title [44:56] |

## Core Mechanics & Invariants
- **Why a central server avoids conflicts:** A relational database with transactions applies updates one at a time in serial order, so there is one primary copy and no merge problem [05:25]
- **Three properties that replace the vague term:** Eventual delivery (the network is not down forever, with no bound on delay), convergence (same messages received means same state, even in a different order), and no data loss [14:35]
- **Eventual delivery with an unbounded delay is fine:** The speaker's example is two weeks hiking a volcano in Iceland with no signal, so the message delay is two weeks, and that is accepted [15:21]
- **Operations on the document tree:** Assign a value to a field, insert into a string, insert an item into an ordered list, add a key to a map, and delete an entry. The document is a tree of maps and ordered lists [17:40]
- **Operational transformation by example:** The document H E L O has indexes 0 to 3. The green editor inserts a second L at position 3. The purple editor inserts an exclamation mark at position 4. Forwarded unchanged, the second operation gives "Hell!O", so it must be rewritten to position 5 [26:14]
- **Operational transformation needs a server:** The server tracks simultaneous operations and rewrites them. The design most systems inherit is Jupiter from 1995, used by Google Docs and Etherpad, and Google Wave which is now Apache Wave. The first 1980s paper was incorrect and said so [27:46]
- **Why that fails for end to end encryption:** A transforming server must see message content, and the goal is to avoid a central server and to avoid a server that sees content [28:32]
- **CRDT definition:** A family of data structures where several nodes change data concurrently and merge automatically. The merge functions let operations apply in a different order and give the same result [29:20]
- **RGA, replicated growable array:** It came out of a Korean research group in 2011. Each letter gets a unique ID, such as 0a, 1a, 2a, 3a for H E L O [30:05]
- **ID construction rule:** An ID is a number plus a node letter. The number is one greater than the highest number in the document, so both nodes pick 4, and the node letters A and B make 4a and 4b unique [30:53]
- **Operations name an anchor ID, not an index:** "Insert L with ID 4a after 2a" and "insert exclamation mark with ID 4b after 3a". The ID 3a still means the letter O after the first insert, so both replicas end with the same text and the network does not transform anything [32:29]
- **Deletion is a flag:** Mark the ID as deleted and hide it in the user interface. This is called a tombstone [33:16]
- **Same-position inserts, worked example:** Start with A B C with IDs 1a, 2a, 3a. One side inserts X (4a) and Y (5a) after A. The other side inserts P (4b) and Q (5b) after A. Both sides must reach A, P, Q, X, Y, B, C [35:35]
- **The skip rule:** Start after the anchor, look at the next element, and skip it while its ID is greater than the incoming ID. Compare the number first, then the letter. Stop at the first smaller ID. So 4b and 5b are skipped for 4a, and the insert lands before 2a [36:22]
- **Concurrent deletes are idempotent:** Deleting the same letter twice is the same as deleting it once, and insertions never replace each other, so "hey everyone" and "hey folks" can merge into "hey everyone folks" or "hey folks everyone" [38:40]
- **Map merge by presence reasoning:** Blue map plus a concurrent insert of red on one side, and a concurrent reset to the empty map plus insert of green on the other, must give red and green but not blue [42:34]
- **Causal context:** To avoid wiping out red, the merge must remember what the map held when it was set to empty. A little extra information is passed around, and the speaker compares it to the data types feature of the database he calls "react" [43:20]

> **Extractor Note:** The captions read "react" for a database with a data types feature and an HTTP header. This is probably a mis-caption of a different product name, but the transcript does not confirm it, so the term is quoted as heard.

> **Extractor Note:** The captions read "Ethopad" and "CRTDTS" in places. These are quoted as heard and are probably mis-transcriptions of Etherpad and CRDTs, since the speaker uses "Etherpad" style naming in the same list of Jupiter-based systems.

## Failure Modes, Incentives & Boundary Conditions
- **Server centralization costs:** Without a connection nothing can be saved or edited, the save is synchronous so the user does not know if the request got through, every keystroke would wait a network round trip, and the server is a single point of failure and can be blocked or hit by denial of service attacks [06:55]
- **Order ambiguity across data centers:** Data center one sees blue then red, and data center two sees red then blue. If adding an item means appending, the two lists end in different orders [10:44]
- **Delete versus edit with no right answer:** One side changes "buy milk" to "buy soy milk" while the other deletes the item. If delete wins, the soy milk fact is lost. If the edit wins, the deletion is lost [13:01]
- **Last writer wins loses data:** It picks one change by timestamp and discards the other, which breaks the third property [16:06]
- **Same-position inserts diverge without the skip rule:** If the message "insert X with ID 4a after 1a" is applied directly after 1a, X lands before P and Q on one replica, and the replicas disagree [35:35]
- **Concurrent inserts at one place can give junk:** The merged text "everyone folks" is not an English word. The speaker accepts this, notes Google Docs does the same with no warning, and says grammar-aware merging has been tried and does not work [39:25]
- **Tombstones grow without bound in this design:** IDs act as addresses, so a deleted ID cannot be forgotten. Undo, reordering list items, and storing IDs efficiently are also open questions [40:14]
- **Naive map reset wipes concurrent inserts:** Applying "set map to empty" without the causal context removes red, which was added concurrently [42:34]
- **Schema tampering from per-field merging:** Delete of a whole to do item on one side and done true on the other leaves done true with no title, because the same reasoning that worked for colors now breaks the implicit schema [44:56]
- **Every fix to the schema problem gives something up:** Deletion wins and the edit is lost. Resurrecting the title brings back the deleted item and forgets the deletion. Treating an empty-map overwrite differently from delete and re-add is another choice [46:26]
- **Weights and priorities do not remove the impasse:** Two operations with equal weight still need an arbitrary winner. A schema flag such as delete wins or update wins is hard to explain to developers without a PhD in distributed systems [50:21]

## See the Matrix (3 Questions to Ask in the Wild)
1. In this system, when two users or two services change the same record while one of them is offline or delayed, what rule picks the result, and does that rule silently discard one of the changes?
2. Do the replicated edits refer to data by position or index, or by a stable unique ID, and what happens to an in-flight edit when an earlier insert lands first?
3. When a record or object is deleted in one place and a field inside it is edited in another place, what does the merged result look like, and does it still satisfy the schema that readers expect?

<details>
<summary><strong>Timestamped Evidence Ledger (Click to expand)</strong></summary>

| # | Time | Claim | Verbatim Transcript Snippet |
| :--- | :--- | :--- | :--- |
| 1 | [05:25] | A relational database with transactions applies updates one at a time, so one primary copy avoids conflicts. | "we actually have serialization going on and that is these updates are actually applied in a sequential order, in a serial order" |
| 2 | [14:35] | Eventual delivery assumes the network comes back after a finite but unbounded time. | "we're going to assume that after some finite amount of time, you get a network connection again" |
| 3 | [16:06] | Last writer wins picks a winner by timestamp and throws the other change away. | "pick one of them arbitrally based on the time stamp as being the winner and the other ones were just going to throw away" |
| 4 | [26:59] | Operational transformation needs the server to rewrite operation positions. | "it has to transform the messages, rewriting this three to four" |
| 5 | [30:53] | RGA identifier numbers are one greater than the highest number in the document. | "we chose one greater than the highest number we have so far in the document" |
| 6 | [33:16] | Deletion keeps the ID and only flags it as deleted, called a tombstone. | "just to set a flag for every ID and say that if it's deleted then the ID actually remains there" |
| 7 | [36:22] | The insert rule skips elements with greater IDs until a smaller ID is found. | "we keep skipping until we find an element that is less than the ID of the incoming operation" |
| 8 | [42:34] | Setting a map to empty must remember the map state at that moment. | "we have to somehow remember what the state of the map was" |
| 9 | [44:56] | Merging field by field can leave an object that breaks the implicit schema. | "this merge here has essentially tampered with our schema" |
| 10 | [46:26] | The speaker says it is not known how to expose concurrently editable structures to applications cleanly. | "we simply don't know how to expose these kind of concurrently editable data structures to application" |

</details>
