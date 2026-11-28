# DEF CON 19 - Moxie Marlinspike - SSL And The Future Of Authenticity
**Speaker:** Moxie Marlinspike | **Duration:** 46:22 | **URL:** https://www.youtube.com/watch?v=UawS3_iuHoA | **Captions:** auto-en | **Visual Dependency:** low | **Schema:** A | **System Regime:** Complex

> **Core Thesis:** The certificate authority system fails because it lacks trust agility: users cannot cheaply revise a trust decision or choose their own trust anchor, so inverting who initiates trust, as Convergence does with notaries, fixes what DNSSEC and fewer authorities cannot.

## Visual Map (Parts -> Connections -> Pattern)
```mermaid
flowchart TD
    A["Server asks a CA to certify it"] -->|"browser must accept that CA"| B["About 650 organizations can sign"]
    B -->|"removing one breaks many sites"| C["Users locked into trusting forever"]
    C -->|"no penalty for failure"| D["Breaches carry no consequence"]
    D -->|"weak vetting persists"| A
    C -->|"fix is to invert initiation"| E["Client asks notaries to vouch"]
    E -->|"network perspective"| F["Notaries fetch the cert themselves"]
    F -->|"compare with what the site sent"| G["Trust can be revised any time"]
    G -->|"user picks the anchor"| E
```

| Conventional Assumption | First-Principles Reality | Concrete Story / Proof Anchor |
| :--- | :--- | :--- |
| A major breach hurts the authority that suffered it. | The market did not punish the authority. A browser or user cannot drop a large authority without breaking a quarter to a fifth of the internet, so there is no real sanction. | The authority was hacked in March, again twice later that month and again the next month, lost no customers, and its CEO was named entrepreneur of the year at the RSA conference. [11:04] |
| A sophisticated, state-level attacker is the threat to certificate security. | The attacker was a beginner who followed a video tutorial. The real story is that certificates are issued carelessly every day. | The attacker's referer on the speaker's web server was a Hack Five video on using SSL strip, and the same IP address that the authority published downloaded SSL sniff the morning after. [08:45] |
| Authenticity was a carefully engineered part of SSL. | The designer says it was added late as a hand wave, for a tiny internet that was expected to have around 10 secure sites. | The designer, Kip Hickman, said "we just threw that in at the end" and that nobody thought about scaling because Yahoo was a web page with 30 links. [17:11] |
| DNSSEC is distributed, so it removes the centralized authorities. | Information is distributed but trust stays centralized and hierarchical, and the user loses the ability to remove a party such as the operator of the .com and .net TLDs. | Three classes must be trusted under DNSSEC: registrars, TLDs and the root. Step one of deploying is an account with GoDaddy. [31:02] |
| Fewer authorities, or scoped authorities, would fix the system. | Fewer authorities worsens the scaling problem. Scoping is a low bar because people may not trust their own state either. The missing property is trust agility. | Remembering when there was only one authority, the move from about 20 secure sites to 2 million, and the DHS and state of China scoping example. [22:32] |

## Core Mechanics & Invariants
- **Invariant of any secure protocol:** it must provide secrecy, integrity and authenticity, and if one of the three fails the whole protocol falls apart. SSL did acceptably on the first two. Authenticity is where the real problems are. [11:49]
- **How certificates work today:** every site has a certificate that is known to be authentic because a certificate authority signed it. The server initiates: it asks an authority to certify it, and the certificate reaches the user through the site. [14:53]
- **Why one authority cannot be removed:** the speaker says the best response to distrusting a large authority is to delete it from the browser trust database. That makes somewhere between a quarter and a fifth of the internet disappear. A browser vendor is in the same position as a user. [24:51]
- **Trust agility, property one:** a trust decision can be easily revised at any time. The speaker rejects trusting an organization forever, regardless of whether it keeps earning the trust and without any incentive to behave well. [26:24]
- **Trust agility, property two:** individual users, or their browsers, decide where to anchor their trust. The speaker argues the data at risk belongs to the users, not to the site administrator, so users should choose. [27:10]
- **The inversion:** today there are three entities, the client, the server and the authority, and the server starts the trust transaction. In the inversion the client starts it and asks the authority to certify the site. Scoping then matters less, because a user in China can ignore a US authority and pick another one. [28:42]
- **DNSSEC proposal step by step:** put the SSL certificate in the DNS record. The client does a DNS lookup and gets the IP address plus the server certificate. It checks that the certificate seen at connect time equals the one in the DNS response, which is trusted because DNSSEC signed it. [29:29]
- **Perspectives mechanism:** the client receives a certificate and asks a notary which certificate it sees for paypal.com. The notary connects on its own network path, gets its own certificate and returns it. The client compares the two. Many notaries around the world give a constellation of trust. [35:36]
- **Why this is not new:** the speaker says current SSL issuance already uses network perspective. The authority emails a verification code to the site and issues the certificate if the administrator sends it back. The change is that the user initiates it. [36:23]
- **Convergence fixes to Perspectives:** the client sends what it saw, so the notary does not need to poll and notary lag goes away. The client caches a good certificate locally, so it leaks history only on the first visit or when the certificate changes. [38:41]
- **Notary bouncing:** the client randomly picks one configured notary as the bounce and tunnels SSL through it to all the other notaries. The bounce is a dumb proxy that knows who you are but not what you ask. The destination notaries know what you ask but not who you are. [39:27]
- **Configuration details:** connections to notaries use static pre-shared keys set when the notary is added. The protocol is REST with pluggable back ends, such as DNSSEC validation. A threshold sets what percent of notaries must agree, and the speaker thinks the default is consensus. [41:48]
- **Direction of the incentive:** in the current system one bad authority is fatal for you. With notaries the more you configure the better off you are, because all of them must collude to intercept, and removing one breaks nothing. [42:34]

> **Extractor Note:** The captions render the first authority as "kodo" and "Komodo". The names of the Perspectives authors are heard as "Dan winland David Anderson and Adrien perig". The transcript says "Ian" where the speaker appears to mean the root DNS organization. The slide images for the threat matrix, the SSL Observatory maps and the Convergence screenshots are not in the transcript.

## Failure Modes, Incentives & Boundary Conditions
- **No consequence for failure:** after the CEO claimed a clinical, state-driven attack, the attacker turned out to be following tutorials, and the authority suffered no loss. The incentive to vet carefully is therefore weak. [11:04]
- **Issuance with no real validation:** Mike Zusman obtained a certificate for login.live.com just by asking. Another person obtained one for mozilla.com with no validation. A code signing certificate for Microsoft Corporation went to attackers who were never identified. [17:56]
- **Cheap or careless authorities:** a certificate authority published its key in a public web server directory and has left it there since 2009. A new account on a bargain site logged the speaker into other people's accounts. A CA certificate from one vendor was mentioned at about 50 Grand. [19:28]
- **Many parties can intercept:** the EFF SSL Observatory counted 650 organizations that can sign certificates and so intercept. The speaker says nobody is clean, because one authority also ran lawful intercept services for governments. [21:47]
- **Lock-in is a timing problem:** the trust decision is made once and cannot be undone later without breaking sites. Under DNSSEC it is worse, because the user can still remove one authority from the trusted list but cannot stop that company from running the .com and .net TLDs. [34:03]
- **Perspectives limits:** it works only for the initial connection, so it cannot remove authorities fully because images, CSS and JavaScript stay uncovered. Asking a notary leaks connection history. Notary caching with periodic polling makes answers invalid for the poll interval after a site changes its certificate. [37:09]
- **City Bank problem:** a site with a couple of hundred certificates, each on a different SSL accelerator, shows each notary and the browser a different certificate. That looks identical to an attack, so a warning appears. The speaker found it is the only such site he could find, and says a few sites might have to change practice. [44:08]
- **Captive portals:** a portal blocks internet traffic until payment details are entered, so the notaries cannot be reached and the user must switch Convergence off. The proposed fix is to run the protocol over DNS, which portals almost always let out. [44:53]
- **Boundary stated by the speaker:** the work is in beta, released the day before the talk. Adoption needs implementation in the four major browsers, though websites would not have to change anything. [43:20]

## See the Matrix (3 Questions to Ask in the Wild)
1. If one party in this system turned out to be malicious tomorrow, could we remove it without breaking anything that depends on it?
2. For each trust decision in this design, who initiates it, who gets to choose the anchor, and for how long are we committed to that choice?
3. When this component fails or is breached, what concrete penalty does its operator actually bear, and is anyone positioned to apply it?

<details>
<summary><strong>Timestamped Evidence Ledger (Click to expand)</strong></summary>

| # | Time | Claim | Verbatim Transcript Snippet |
| :--- | :--- | :--- | :--- |
| 1 | [04:48] | The breached authority certified a large share of all certificates. | "according to Netcraft they certify somewhere between a quarter and a fifth of the certificates on the internet today" |
| 2 | [11:04] | The breached authority suffered no business consequences. | "what happened to them nothing their business didn't suffer they didn't lose customers they didn't get sued" |
| 3 | [11:49] | A secure protocol needs secrecy, integrity and authenticity together. | "any secure protocol needs to provide three things secrecy integrity and authenticity" |
| 4 | [15:39] | The SSL designer said the authenticity part was added at the end. | "he's like oh that whole authenticity thing he's like yeah we just threw that in at the end" |
| 5 | [24:51] | Removing the big authority from the browser would break a large part of the internet. | "somewhere between a quarter and a fifth of the internet just disappears totally breaks" |
| 6 | [25:38] | The system locks users into trusting an authority permanently. | "we made a decision to trust Komodo and now we are locked into trusting them forever" |
| 7 | [30:15] | In DNSSEC the information is distributed but the trust stays centralized. | "the information in the DNS records is distributed across the various zones on the internet but the trust is incredibly centralized and hierarchical" |
| 8 | [37:55] | Notary caching caused lag after a site changed its certificate. | "the notary would cach the response so that it wasn't constantly having to connect out to all these sites" |
| 9 | [39:27] | Convergence picks one random notary as a bounce for privacy. | "randomly select one of the notaries and uh assign it as a bounce and you connect to that notary" |
| 10 | [45:39] | The closing test for any authenticity proposal is who must be trusted and for how long. | "whenever someone is proposing another authenticity system I think the question that we should all ask is who do we have to trust and for how long" |

</details>
