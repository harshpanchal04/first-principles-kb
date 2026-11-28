# Domain Modeling Made Functional - Scott Wlaschin
**Speaker:** Scott Wlaschin | **Duration:** 51:40 | **URL:** https://www.youtube.com/watch?v=Up7LcbGZFuo | **Captions:** auto-en | **Visual Dependency:** low | **Schema:** A | **System Regime:** Complicated

> **Core Thesis:** Build the domain model from products and choices in a static type system, so optionality, constraints, linked fields and business rules sit in the design itself, the compiler checks them, and illegal states cannot be written.

> **Extractor Note:** The auto-caption renders the speaker's self-introduction as "Claude Russian" [04:42]. The title gives the name Scott Wlaschin, and the card uses the title. The talk mentions slides (a record type, the quiz, pile diagrams) that the transcript does not show. Only the spoken description is used here.

## Visual Map (Parts -> Connections -> Pattern)
```mermaid
flowchart TD
    A["Design is a string and boolean record"] -->|"leaves open"| B["Optional, constraints, links, logic unclear"]
    B -->|"fixed by"| C["Products and choices as types"]
    C --> D["Option, wrapper types, choice types"]
    D -->|"makes"| E["Rules live in the design"]
    E -->|"compiler checks"| F["Illegal states do not compile"]
    F -->|"shared words feed"| G["Ubiquitous language"]
    G -->|"improves"| A
```

| Conventional Assumption | First-Principles Reality | Concrete Story / Proof Anchor |
| :--- | :--- | :--- |
| A record of strings and a boolean is a design. | It cannot say which fields are optional, how long a string may be, which fields change together, or when a flag is set. The answers live in scattered code or documents. | The opening quiz record with a middle initial and an email verified flag. The speaker lists four unanswered questions: which values are optional, what the constraints are, which fields are linked, what the domain logic is [04:42] |
| Make a type for a pair by writing a class. | A type is a set of possible values. A pair multiplies the sizes of its parts. A choice adds them. | Four items times four items gives 16 pairs. Two booleans give 4 pairs. Four Fahrenheit plus four Celsius gives 8 inputs [23:23] |
| Null is just a missing string. | Null is a value that claims to be a string and fails when used. A missing value needs its own choice: something or nothing. | The length function that accepts a string. The compiler accepts null, then the program crashes on access [30:24] |
| A flag guarded by documentation protects a security rule. | A wrapper type with a private constructor lets only one service create the value. The rule is then in the design. | The email verified flag becomes a choice of unverified or verified email. Only the verification service can make a verified email [42:02] |
| The business rule as first stated is the requirement. | The rule is a first draft. The model forces a precise question, and the business may want a weaker rule. | A contact needs an email or a postal address, three cases. The speaker then asks again, and the rule becomes at least one way of being contacted [48:10] |

## Core Mechanics & Invariants
- **Why design quality comes first:** The speaker treats software development as a pipeline. Garbage in gives garbage out, so bad or unclear requirements give a bad product however good the coding is. This talk targets the input side, the design phase [01:37]
- **Four questions on one record:** The quiz record is read against four questions: which values are optional, what are the constraints, which fields are linked, what is the domain logic. Each answer is later moved into the types [04:42]
- **Bounded context:** The speaker says one enterprise-wide model with one set of words is doomed to failure. A business is divided into bounded contexts. Inside one, a word means the same to everybody. Across a boundary it may not [13:11]
- **Ubiquitous language in code:** The code uses the domain experts' words, not technical ones, so the reader sees the domain model. The example is a card game with Suit, Rank, Card, Hand, Deck, Player and Game [14:45]
- **Nouns as data, verbs as functions:** A vertical bar means a choice. A card is a pair of a suit and a rank. A hand is a list of cards. An arrow is a function. A deck goes in, and a new deck plus a card comes out. The deck is immutable [16:18]
- **Persistence ignorance:** The card model has no tables, keys, classes, inheritance or interfaces. It is one page of executable code. The speaker says it replaces a separate UML diagram that would drift out of sync [17:51]
- **Types as sets, products multiply:** A function input is a set of possible values. A pair takes one item from each pile, so sizes multiply. A pair of booleans has 2 times 2 = 4 values. A pair of ints is written int times int [21:48]
- **Choice types add:** The temperature type is a tagged choice, F with an int or C with a float. The tag keeps the cases apart even when both hold numbers. A payment method has three cases: cash, check with a check number, credit card with a card type and card number [24:09]
- **Pattern matching mirrors construction:** To use a choice value, the code needs one case per option. Matching also extracts the data attached to that case in one step [25:42]
- **Closed set versus open set:** With inheritance, anything that implements the interface is valid, so the set is open. In the choice type, all cases and their data sit in one place and the set is closed. The speaker says business modeling often wants the restricted set [27:14]
- **Types do two jobs:** Types give type checking and domain modeling at once. The compiler can then check domain logic. The speaker compares it to compile-time unit tests: code that breaks the model will not compile [28:50]
- **Option replaces null:** Null is removed from the set of valid values. An optional value is a choice of Some with a value or Nothing. The generic type is called option, so the name has a string option or an int option without repeated code [31:11]
- **Single case wrappers:** An email address wraps a string but is not a string. A customer ID wraps an int but you cannot add five to it. An email address and a phone number cannot be swapped by accident, and the same holds for a customer ID and an order ID [34:17]
- **Validation at the edge:** The creation function takes a string and returns an optional email address. The signature itself says it can fail, with no exception to look for. A constrained string of 50 characters works the same way [35:50]
- **Immutability closes the loop:** Once a value is made, nobody can change it. The speaker says you never check it again, so defensive programming moves to the edge of the app where JSON or database data enters [36:37]
- **Wrap domain numbers:** An order line quantity is a new type, not a plain int. The speaker says a quantity of 9999 or a negative number is probably a bug, and the wrapper checks the value once at creation [38:10]
- **Split linked fields:** Names and email are separate types. A contact holds the name and the email contact info. They can be saved in separate transactions [38:57]
- **Verified email as a choice:** The verification service takes a normal email address plus a hash and may return a verified email. The verified email type has a private constructor. The contact holds either an unverified email address or a verified email [41:14]
- **Three cases for the either-or rule:** Email only, postal address only, or both. The case with both missing is not in the type, so it cannot be constructed [46:38]
- **Primary and secondary contact:** The final rule uses a contact method choice (email, postal address, and others such as Twitter or Skype) in a required primary field and an optional secondary field [48:10]
- **Vocabulary growth:** Concepts such as email address, verified email address, personal name and email contact appeared during modeling. The speaker says these are the words the business would use [44:19]

> **Extractor Note:** The speaker says "we now have like twenty types" after the final model [47:23]. This is a rough spoken count, not a measured number. Also, "blubbers" in the transcript at [08:35] is a garbled auto-caption for the speaker's short name for boring line of business applications, and the card does not rely on it.

## Failure Modes, Incentives & Boundary Conditions
- **Rules in code, not in design:** A validation rule somewhere in the code does not show in the design. A reader must hunt for the piece of code that applies it, and the speaker names this as a problem for the quiz record [03:09]
- **Same word, different meaning:** A product for sales is not a product in the warehouse. A customer in marketing is not a customer in finance. One generic customer that matches everybody fails, so the model needs bounded contexts [13:11]
- **Null accepted by the compiler:** The type checker accepts null for a string. The failure appears only when the code uses the value, so the type gave a false promise [30:24]
- **Open set of cases:** With inheritance an unexpected class such as the speaker's evil payment method can implement the interface and be valid. Adding a real payment method then needs wider business change, not just a new subclass [27:14]
- **Marker interface and scattered files:** The object-oriented version of a choice needs an empty interface and one file per subclass. Data modeling code mixes with implementation code and is spread across files [26:27]
- **Raw primitives invite bugs:** A plain int for an order quantity allows nine thousand or negative values. The speaker says people skip the new class because it is too much work, and a bug appears later [38:10]
- **Flag anyone can set:** A boolean verified flag can be set by anyone. The speaker says this is a security risk, because an attacker who changes it could trigger a password reset to the wrong address [40:28]
- **Both-optional trap:** If email and postal address are both required, the rule is wrong. If both are optional, both can be missing, which also breaks the rule. The model needs a three-case choice [45:04]
- **Rule drift with the business:** The first stated rule may not be what the business wants. The model made the rule precise enough to question, and the rule changed [48:10]
- **Not the same logic:** The primary and secondary contact design allows two email addresses, so it is not the same rule as email or postal address. The new type matches the new requirement only [48:56]
- **Scope left out:** The speaker does not cover state machines or how services work in this talk [49:42]
- **Cost of many small types:** Not established by this source. The speaker only says there are many types but each is short and they fit on one page [47:23]

## See the Matrix (3 Questions to Ask in the Wild)
1. When you read a record or table definition in this codebase, can you tell from the declaration alone which fields are optional, how long each may be and which fields must change together?
2. Where is the code that prevents an impossible combination such as a contact with no way to reach it, and could the data type be changed so that the combination cannot be built?
3. Which boolean flag or plain integer or string in this system carries a business rule, and who is allowed to set it?

<details>
<summary><strong>Timestamped Evidence Ledger (Click to expand)</strong></summary>

| # | Time | Claim | Verbatim Transcript Snippet |
| :--- | :--- | :--- | :--- |
| 1 | [02:23] | A plain string design does not state its length limits. | "can the strings be infinitely long or can they be you know 32 bits long or 64 bits long" |
| 2 | [21:00] | A pair of types multiplies the number of possible values. | "if there are four things in the first pile and there are four things in the second pile how many possible pairs are there altogether" |
| 3 | [23:23] | A choice of two types adds their possible values. | "there's eight there's four possible from this but it's 4 from this part or 4 from this part so that's eight possible combinations" |
| 4 | [27:14] | Inheritance gives an open set of cases. | "importantly I think is that this is it with inheritance it's an open set of choices" |
| 5 | [30:24] | Null as a valid string is a false promise. | "having null as a valid value for a string is really bad because it's not really a string" |
| 6 | [36:37] | Immutable validated values need no repeated checks. | "once you have got a string 50 or once you've got an email address you never have to check it ever again" |
| 7 | [42:02] | A private constructor makes one service the only source of verified emails. | "the only way I can get a verified email is from the verification service because it's the only one has permission to write it" |
| 8 | [44:19] | Modeling surfaced the business vocabulary. | "we've actually discovered something not only have we got a better design we've also got a design actually reflects the terminology" |
| 9 | [45:51] | The model should enforce the rule, not rely on a test or validation. | "rather than saying okay well they can't both be missing but we'll put a unit test in" |
| 10 | [48:10] | The final rule asks for at least one way of being contacted. | "actually now all we want is we have to have at least one way of being contacted" |

</details>
