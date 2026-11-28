# Alto System Project: Dan Ingalls demonstrates Smalltalk
**Speaker:** Dan Ingalls (interviewers not named in the transcript) | **Duration:** 2:08:02 | **URL:** https://www.youtube.com/watch?v=uknEhXyZgsg | **Captions:** auto-en | **Visual Dependency:** high | **Schema:** C | **System Regime:** Multi-regime

> **Core Thesis:** A message-sending language whose every part, including classes and stack frames, is a first-class object lets the system be compiled, debugged and changed while it runs, and that liveness, with a turnaround of a second or two, drives creativity and leverage.

## Visual Map (Parts -> Connections -> Pattern)
```mermaid
flowchart TD
    A["Smalltalk 72 parses tokens as it runs"] -->|"too slow and ambiguous"| B["Smalltalk 76 keyword syntax compiles to bytecodes"]
    G["Alto leaves about 30 K for the user"] -->|"forces"| H["Hashed object table and microcode kernel"]
    H -->|"makes room for"| B
    B -->|"all parts are objects"| C["Contexts and classes are first class objects"]
    C -->|"enables"| D["Debugger and browser written in Smalltalk"]
    D -->|"allows"| E["Live edit of the running system"]
    E -->|"fast turnaround gives"| F["More leverage and new ideas"]
    F -->|"feeds back"| B
```

| Conventional Assumption | First-Principles Reality | Concrete Story / Proof Anchor |
| :--- | :--- | :--- |
| A friendly message syntax costs nothing at run time. | In Smalltalk 72 the programs parsed themselves as they ran, and a token's meaning was unknown until you read what the computer would do. That made the language slow and not compilable. | Smalltalk 72 ran about 20 times slower than competing systems and "could never run really fast" [01:44] |
| A debugger needs special low-level code. | If a stack frame is an ordinary object, the debugger is ordinary Smalltalk code that can inspect a suspended process. | Ingalls interrupts text selection, asks for the full stack, and reads the source that was running [33:55] |
| A machine with 64 K words cannot hold a rich system. | A hashed object table keeps only the working set in memory, so the address space is larger than the physical memory. | The Alto had 64 K words, half went to the display, and about 32 K went to the interpreter, leaving about 30 K [04:59] |
| Graphics primitives must be hand-written assembly. | One bit blit primitive carries the hard work, and the line drawing algorithm above it is editable source code. | The turtle `go` calls `goto`, which calls `draw from`, a few hundred bytes of Smalltalk [61:09] |
| A change that pleases a visitor needs a redesign. | A general numeric method may already accept a different number type. | Steve Jobs wanted smooth scrolling, and converting the pixel count to floating point fixed it while the group was at lunch [46:55] |

## Core Mechanics & Invariants
- **Everything is a message send:** Smalltalk 72 began with the idea to do everything as sending messages, and Ingalls calls this revolutionary for that time [00:57]
- **Three message kinds:** Smalltalk 76 has unary messages like string length, binary messages written with non-alphanumeric characters like arithmetic, and keyword messages whose keywords end with a colon, so multi-parameter calls need few parentheses [03:17]
- **Alto budget:** 64 K 16-bit words of memory, half used by the bitmap display, about 32 K of code to interpret Smalltalk, leaving about 30 K for the user program and the supporting system [04:59]
- **Object pointer split in Smalltalk 74:** a pointer has a class part and an index part, with 512 classes and 128 instances of each, plus pseudo classes for things made in large numbers such as points and rectangles [05:45]
- **Hashed object table:** a pointer is looked up in a hash table to find the object location in memory, so the working set is stored compactly even though the disks hold about 1.5 or 2 megabytes [07:18]
- **Compiled method layout:** class `Rectangle` has part names `corner` and `origin`, a superclass pointer to `Object`, and a message dictionary. The entry `contains:` holds source and a compiled method with a header and bytecodes [15:03]
- **Bytecodes for `contains:`:** push the first instance variable, push the argument, send less than, repeat for the other side, then a boolean and, then return. The send is not a procedure call [16:38]
- **Context object:** a stack frame that is a real Smalltalk object, with pointers to the sender and the method, a program counter, a temp frame, a stack with a stack pointer, the method class, and the receiver `self` [17:27]
- **Step method:** each virtual machine cycle gets the bytecode at the program counter, adds one to the counter, and tests ranges such as "less than octal 200 is a load instruction". This method is a complete simulation of the machine, and it was the first part of Smalltalk 76 written, in Smalltalk 74 [28:24]
- **Inheritance saves space:** `max` in class `Number` asks whether self is less than the argument, which is a message send, so fractions, floating point and large integers inherit the same code. Ingalls says this can make the system five times more compact [25:59]
- **Integers:** only 4,000 small integers exist, and large integers are built piece by piece from them, so `20 factorial` prints [21:18]
- **Boot test:** `3 + 4` runs the whole compiler, and 355 divided by 113 as a floating-point number gives a result very close to pi and tests about 90% of the system [21:18]
- **Microcode:** micro instructions ran at 200 nanoseconds, about five times the memory cycle. Only about a hundred microcode instructions were free, so the byte code stepping kernel went there, and later bit blit [62:43]
- **Bit blit:** one primitive covers character display, line drawing and scrolling. Moving it onto the 8086 cut the interpreter from about 32 K to about 16 K [49:26]
- **Pop-up menus:** easy once a screen rectangle can be saved and another image put there, then restored [64:17]
- **Rotation by recursion:** a bitmap rotates 90 degrees by splitting it into quadrants, moving each to the next quadrant, then repeating inside each one [80:19]
- **Projects:** entering a project gives a new screen, a new scheduler and its own change set. Leaving it swaps the change sets and the window array without repainting [94:56]
- **Squeak path:** the virtual machine is written in Smalltalk, and John Maloney's translator to C produced a file of C equivalent to the interpreter in use [100:31]

> **Extractor Note:** The captions mangle several names and terms. I keep them as heard: "Seymour pepper" at [00:57] (spelled "Seymour Papert" at [76:19]), "Ted Caylor", "Ian Pugh Marta" and "andreas Rob" at [57:12], and "dealer" meetings at [65:03]. The phrase "Smalltalk ad" at [56:25] is probably "Smalltalk 80", because the speaker says "small talk 80" at [77:52]. "Bit foot" at [58:00] means bit blit from context.

### Visual Gaps to Watch Directly
- [14:16] The diagram of class `Rectangle`, its message dictionary, the compiled method and the context object. The transcript gives the field names but not the layout or the pointer arrows. [14:16]
- [30:47] The screen complement effect, and the black flash during evaluation. The captions describe the bits reversing but not how the result looks. [30:47]
- [41:19] The text selection changing from a black block to an outline and then to a two-pixel outline. Only the viewer can judge how faint or clear it looks. [41:19]
- [68:25] The dragon curve, the 89 and 91 degree spirals, the mandala and the Hilbert curve. The recursion is described, but the shapes are not. [68:25]
- [81:05] The recursive rotation with its masks, the garbled intermediate screen, and the final image. The transcript cannot show the garbage turning into a picture. [81:05]
- [97:24] The Squeak mandala as the mouse moves, with rotation, scale and the colour map changing together. [97:24]

## Failure Modes, Incentives & Boundary Conditions
- **Ambiguous meaning blocks compilation:** a Smalltalk 72 token could not be understood without reading what the computer would do with the rest of the sentence, and a compiled program needs unambiguous meaning from the start [02:30]
- **Small machine, working set cost:** with the hashed object table the system may "shake a little bit" and take a while to establish its working set before it runs efficiently [07:18]
- **Meta objects that were not first class:** in Smalltalk 72 classes were not first-class objects and stack frames were not either, so the meta system was less clean and less powerful [08:51]
- **Lost source code:** the routine `comp rect` had no preserved source, so Ingalls decompiled it and then edited the decompiled text [38:41]
- **Editing the live system is dangerous:** a wrong character typed during the change had already happened once, and Ingalls says you must be very careful or be ready to bail out [40:33]
- **Slow hardware shapes the design:** on the Alto, display time was significant, so the group did not update text live while dragging the scroll bar. A faster machine tracked it well [44:36]
- **Scarce microcode:** a hundred free instructions pushed programmers to put one small key piece in microcode, and the same scarcity made Smalltalk 76 leave music and animation behind because they could not share the microcode space [113:00]
- **Simplicity for children lost:** Alan Kay was disappointed that Smalltalk 76 had a more complicated syntax and no animation system, so Ingalls built an animation demo with bit blit [110:43]
- **Hard-to-use preserved images:** the preserved Alto Smalltalk systems are memory dumps, which is why Ingalls wrote a Nova code interpreter to bring them back [105:12]
- **No undo:** the picture editor did not have an undo feature as far as Ingalls remembered [89:49]
- **The closing failure:** a second attempt at the same outline change used the wrong character in the heart of the system, and there was no way to revert a compiled change. Quitting and resuming was the only route, which Ingalls says is the downside of making live changes [124:49]

## See the Matrix (3 Questions to Ask in the Wild)
1. When you inspect a debugging or tracing tool in your system, is it ordinary code in the same language and objects as the application, or does it depend on a separate special-purpose layer?
2. Where is the smallest scarce resource in your stack, such as memory, native code space or a hot path, and what small kernel did you put in it so the rest can stay easy to edit?
3. If you edit the running system in place, what recovery path exists, such as a saved copy, a checkpoint or a revert, for the day the edit itself is wrong?

<details>
<summary><strong>Timestamped Evidence Ledger (Click to expand)</strong></summary>

| # | Time | Claim | Verbatim Transcript Snippet |
| :--- | :--- | :--- | :--- |
| 1 | [01:44] | Smalltalk 72 was very slow because programs parsed themselves while running. | "programs that were parsing themselves as they ran which made them run you know 20 times slower than competing systems" |
| 2 | [04:59] | Half of the Alto memory went to the display. | "half of that space was used up for the bitmap display so that made it an even smaller machine of 64 K" |
| 3 | [16:38] | A bytecode send is a message send, not a procedure call. | "it's not a procedure call it's a message send and so on" |
| 4 | [29:11] | The step simulation was the first part of Smalltalk 76 written, using Smalltalk 74. | "the first part of Smalltalk 76 that was ever written and it was actually written in the earlier version of small talk" |
| 5 | [46:08] | Ingalls found the scrolling change during the lunch break. | "it took me a while to find the part of the system to change and I actually did that" |
| 6 | [62:43] | Microcode space was nearly all used by the base Alto system. | "most of the available microcode so there were only about a hundred instructions available to do other work in" |
| 7 | [100:31] | The translator produced C equivalent to the working interpreter. | "it produced a file of C that was equivalent to the interpreter that we had been using" |
| 8 | [116:12] | Turnaround of a change was a second or two. | "the turnaround time for change for us was typically a second or two" |
| 9 | [124:49] | After the compiled change failed there was no revert. | "there's no way to revert to change now that's compiled" |
| 10 | [125:34] | The system preserved the faulty state, which is the downside of live change. | "it's faithfully preserved everything yes as the downside of making live changes yep it's actually kind of a great demonstration" |

</details>
