### D1
**Key points:**
- The property fails on a list with negative numbers, because the code ignored that two negatives multiply to a positive.
- The failure output shows the generated input that broke the property.
- The library caches the failing input and tries it again in every later run, so a fix is checked against it.
- The minimum list size of 2 is needed because an empty list fails at once for the wrong reason.
**Common traps:**
- Saying the property passes because the unit tests passed. Unit tests cover only the points the author chose.
- Forgetting the minimum size and blaming the empty list failure on the algorithm.
**Sources:** `[Hillel Wayne - Beyond Unit Tests: Taking Your Testing to the Next Level - PyCon 2018](../01_talks/5a60393fdf_hillel-wayne-beyond-unit-tests-taking-your-testing-to-the-ne.md) [10:08]`, `[Hillel Wayne - Beyond Unit Tests: Taking Your Testing to the Next Level - PyCon 2018](../01_talks/5a60393fdf_hillel-wayne-beyond-unit-tests-taking-your-testing-to-the-ne.md) [10:54]`, `[Hillel Wayne - Beyond Unit Tests: Taking Your Testing to the Next Level - PyCon 2018](../01_talks/5a60393fdf_hillel-wayne-beyond-unit-tests-taking-your-testing-to-the-ne.md) [07:49]`

### D2
**Key points:**
- Point checks are hand-written examples. Region checks are properties that a tool runs on many generated inputs.
- A disabled or flaky test needs a question about what real failure it hid. One post-mortem had the check-in that caused an outage also disable the test that would have warned.
- A property names an invariant such as an identity. A contract is an assertion on inputs and outputs at a module boundary.
- A precondition failure points at the caller, and a postcondition failure points at the function itself. Localization is probable, not certain.
**Common traps:**
- Counting coverage percentage as proof that regions are covered. 100% branch coverage still misses ordering bugs.
- Writing a contract that needs the full specification of a function with global state. Partial specification still gives value.
**Sources:** `[Hillel Wayne - Beyond Unit Tests: Taking Your Testing to the Next Level - PyCon 2018](../01_talks/5a60393fdf_hillel-wayne-beyond-unit-tests-taking-your-testing-to-the-ne.md) [03:55]`, `[Hillel Wayne - Beyond Unit Tests: Taking Your Testing to the Next Level - PyCon 2018](../01_talks/5a60393fdf_hillel-wayne-beyond-unit-tests-taking-your-testing-to-the-ne.md) [22:27]`, `[Hillel Wayne - Beyond Unit Tests: Taking Your Testing to the Next Level - PyCon 2018](../01_talks/5a60393fdf_hillel-wayne-beyond-unit-tests-taking-your-testing-to-the-ne.md) [21:40]`, `[Autonomous Testing and the Future of Software Development - Will Wilson](../01_talks/dbc4c7e521_autonomous-testing-and-the-future-of-software-development-wi.md) [10:11]`, `[Autonomous Testing and the Future of Software Development - Will Wilson](../01_talks/dbc4c7e521_autonomous-testing-and-the-future-of-software-development-wi.md) [13:16]`

### D3
**Key points:**
- The two runs diverge, so the end comparison of the next random number from each generator mismatches. A mismatch means a determinism failure to track down.
- The mismatch appears only in the sampled runs. The check is not exhaustive and only finds such problems sooner rather than later.
- The team can conclude that determinism is broken somewhere. The team cannot conclude from a clean sample that no leak exists.
- A clock check in an if statement is a named source of non-determinism, and programmers still get this wrong.
**Common traps:**
- Saying every run will be flagged. Only about 1% are run twice.
- Saying a clean 1% sample proves determinism.
**Sources:** `["Testing Distributed Systems w/ Deterministic Simulation" by Will Wilson](../01_talks/1f0cdbfa8e_testing-distributed-systems-w-deterministic-simulation-by-wi.md) [14:42]`, `["Testing Distributed Systems w/ Deterministic Simulation" by Will Wilson](../01_talks/1f0cdbfa8e_testing-distributed-systems-w-deterministic-simulation-by-wi.md) [13:57]`, `["Testing Distributed Systems w/ Deterministic Simulation" by Will Wilson](../01_talks/1f0cdbfa8e_testing-distributed-systems-w-deterministic-simulation-by-wi.md) [15:29]`

### D4
**Key points:**
- Agreement to many places is evidence that asks for an explanation. It is not proof.
- A numeric artifact can sit at a far decimal. Knuth's constant matched to 15 places and failed at the 16th because an integration formula needed a continuous fourth derivative.
- A pattern can hold on the checked cases and fail beyond them. Two GCD analyses agreed to 11 decimals and then differed.
- Publish the pattern with its exact scope so outsiders can attack it. Knuth's sequences got seven comments in a day, and Stromquist proved the closed form.
- State only the cases that were checked, as Knuth did for 3, 4, 5 and 6 rows.
**Common traps:**
- Treating a long match as the mechanism.
- Claiming the pattern for cases that were never checked.
**Sources:** `[Stanford Lecture: Don Knuth—"A Conjecture That Had To Be True" (2017)](../01_talks/dc93eb83f7_stanford-lecture-don-knuth-a-conjecture-that-had-to-be-true.md) [54:07]`, `[Stanford Lecture: Don Knuth—"A Conjecture That Had To Be True" (2017)](../01_talks/dc93eb83f7_stanford-lecture-don-knuth-a-conjecture-that-had-to-be-true.md) [54:55]`, `[Stanford Lecture: Don Knuth—"A Conjecture That Had To Be True" (2017)](../01_talks/dc93eb83f7_stanford-lecture-don-knuth-a-conjecture-that-had-to-be-true.md) [22:12]`, `[Stanford Lecture: Don Knuth—"A Conjecture That Had To Be True" (2017)](../01_talks/dc93eb83f7_stanford-lecture-don-knuth-a-conjecture-that-had-to-be-true.md) [49:19]`, `[Stanford Lecture: Don Knuth—"A Conjecture That Had To Be True" (2017)](../01_talks/dc93eb83f7_stanford-lecture-don-knuth-a-conjecture-that-had-to-be-true.md) [23:00]`

### D5
**Key points:**
- The interviewer asks for numbers from real users or real cohorts, such as placements or returning users, not recruiter enthusiasm.
- Recruiter talk is cheap. The recruiting model was called unvalidated until placements exist.
- A market figure that is too big makes investors stop believing the pitch. Flexport was told really big markets are bad for startups.
- A smaller figure backed by real cohort data, such as 20 to 30 of 50 users returning daily, is the stronger kind of claim.
**Common traps:**
- Predicting the interviewer rewards the largest market number.
- Treating a viral video or a friendly recruiter as proof of a sharing channel or a model.
**Sources:** `[Office Hours at Startup School 2013 with Paul Graham and Sam Altman](../01_talks/3cbdd23dbf_office-hours-at-startup-school-2013-with-paul-graham-and-sam.md) [08:30]`, `[Office Hours at Startup School 2013 with Paul Graham and Sam Altman](../01_talks/3cbdd23dbf_office-hours-at-startup-school-2013-with-paul-graham-and-sam.md) [27:48]`, `[Office Hours at Startup School 2013 with Paul Graham and Sam Altman](../01_talks/3cbdd23dbf_office-hours-at-startup-school-2013-with-paul-graham-and-sam.md) [13:09]`, `[Office Hours at Startup School 2013 with Paul Graham and Sam Altman](../01_talks/3cbdd23dbf_office-hours-at-startup-school-2013-with-paul-graham-and-sam.md) [13:55]`

### D6
**Key points:**
- JSON, XML and ASN.1 describe the shape of messages, not their order. A file API where read before open is illegal is the example.
- Add a contract checker between client and server that watches the protocol and says what went wrong and who went wrong.
- Without instrumentation, with 20 things connected, nobody can be blamed and the consumer just reboots.
- On a violation, log to stable storage and stop, and let a supervisor elsewhere restart. Do not repair in place.
- The error kernel, the part that must be correct, stays small and is written by the most experienced people.
**Common traps:**
- Saying a stricter schema fixes an ordering disagreement.
- Having the failing process repair itself in place.
**Sources:** `[The Do's and Don'ts of Error Handling • Joe Armstrong • GOTO 2018](../01_talks/fc4a6d2d10_the-do-s-and-don-ts-of-error-handling-joe-armstrong-goto-201.md) [40:00]`, `[The Do's and Don'ts of Error Handling • Joe Armstrong • GOTO 2018](../01_talks/fc4a6d2d10_the-do-s-and-don-ts-of-error-handling-joe-armstrong-goto-201.md) [43:52]`, `[The Do's and Don'ts of Error Handling • Joe Armstrong • GOTO 2018](../01_talks/fc4a6d2d10_the-do-s-and-don-ts-of-error-handling-joe-armstrong-goto-201.md) [20:30]`, `[The Do's and Don'ts of Error Handling • Joe Armstrong • GOTO 2018](../01_talks/fc4a6d2d10_the-do-s-and-don-ts-of-error-handling-joe-armstrong-goto-201.md) [25:54]`, `[The Do's and Don'ts of Error Handling • Joe Armstrong • GOTO 2018](../01_talks/fc4a6d2d10_the-do-s-and-don-ts-of-error-handling-joe-armstrong-goto-201.md) [22:49]`

### D7
**Key points:**
- With a signed index and a narrow contract that it does not wrap, the compiler may promote the index to 64 bits and fold the plus one into the address.
- With unsigned, the compiler must keep 32-bit wrap, and the bzip2 inner loop got over twice as many instructions.
- Unsigned wrap is defined, so a tool cannot report it as an error. A routine that used only unsigned arithmetic hid a memory safety error.
- A narrow contract passes when it is checkable, valuable, easily explained and compatible with existing code.
**Common traps:**
- Saying unsigned is the careful choice for an index.
- Saying a defined wrap makes the program correct. A defined result can still be wrong.
**Sources:** `[CppCon 2016: Chandler Carruth “Garbage In, Garbage Out: Arguing about Undefined Behavior..."](../01_talks/e2d918fc17_cppcon-2016-chandler-carruth-garbage-in-garbage-out-arguing.md) [48:38]`, `[CppCon 2016: Chandler Carruth “Garbage In, Garbage Out: Arguing about Undefined Behavior..."](../01_talks/e2d918fc17_cppcon-2016-chandler-carruth-garbage-in-garbage-out-arguing.md) [43:57]`, `[CppCon 2016: Chandler Carruth “Garbage In, Garbage Out: Arguing about Undefined Behavior..."](../01_talks/e2d918fc17_cppcon-2016-chandler-carruth-garbage-in-garbage-out-arguing.md) [36:55]`, `[CppCon 2016: Chandler Carruth “Garbage In, Garbage Out: Arguing about Undefined Behavior..."](../01_talks/e2d918fc17_cppcon-2016-chandler-carruth-garbage-in-garbage-out-arguing.md) [21:32]`
