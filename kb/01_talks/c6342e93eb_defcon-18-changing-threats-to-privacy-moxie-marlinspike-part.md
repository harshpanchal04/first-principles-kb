# Defcon 18 Changing threats to privacy Moxie Marlinspike Part

## Provenance
- **Talk ID:** `c6342e93eb`
- **Speaker:** Moxie Marlinspike (from the title; the captions read "Moxy Marlin Spike")
- **Verified URL:** https://www.youtube.com/watch?v=eG0KrT6pBPk
- **Duration:** 42:50
- **Caption Type:** auto-en
- **Visual Flag:** low
- **Model ID:** claude-haiku-5-5
- **Schema:** A
- **Tier:** 2

## Core Problem

**Speaker Claim:** In the 1990s the government wanted to limit spread of cryptography. The proposed answer was key escrow, embodied in the Clipper chip, which would be built into every consumer communications device and give the government a master key [03:52]. The speaker says the government would have "the equivalent of a master key which they could then use to decrypt anything" [04:40].

**Speaker Claim:** The speaker says the naive view of secrecy fails because information copies. He contrasts a banana, which exists once however many people share it, with information, where "every time I share information uh I'm copying it" [04:40].

**Speaker Claim:** He says cypherpunks predicted that ubiquitous cryptography would bring anonymous digital cash, the end of intellectual property, impossible surveillance and fallen governments [07:44]. He says only the first prediction, ubiquity, held: "this turned out to be their most precient prediction" [06:58].

**Speaker Claim:** His current thesis is that the future is social democracy, not fascism, and that "surveillance is probably at an all-time high while privacy is probably at an alltime low" [07:44][08:29].

**Speaker Claim:** The core problem he names is the "choice that isn't a choice". A small choice, such as carrying a phone or allowing a JavaScript file, grows into a choice to participate in society or not [09:18][16:24].

**Extractor Note:** The transcript reads "precient", "eventally" and "cyper punks" in places. These are caption errors for "prescient", "eventually" and "cypherpunks". The speaker's intent is clear from context.

## Invariants & Constraints

**Speaker Claim:** Data that accumulates in one place becomes more valuable, so eavesdroppers move to that place. He cites the NSA splitter in room 641A at an AT&T facility as an example [21:45].

**Speaker Claim:** A social network has a no-network effect. A new communications channel is worth little until most people join, and the old informal channels disappear when it succeeds [11:02][11:48].

**Speaker Claim:** Google sharing must keep normal browsing unchanged. Traffic to services that do not need a login goes through the proxy, and traffic to services that need a login does not go through it [25:38][26:24].

**Speaker Claim:** On mobile, VoIP signaling needs a persistent connection. That connection stops the device from sleeping and drains the battery [37:56].

**Speaker Claim:** Deniability and authenticity pull against each other. A signature proves authorship to everyone, so it is not deniable. A message authentication code (MAC) key is known to both parties, so either party could have made the message [35:37][36:23].

**Extractor Note:** The speaker does not give a battery or latency number for the VoIP case. The battery claim is qualitative only.

## Exact Mechanism/Architecture

**Google sharing (speaker's project):**
- **Speaker Claim:** The system has two parts, a Firefox add-on and a custom proxy server [25:38].
- **Speaker Claim:** The add-on sends requests to non-login Google services to the proxy. These include search, News, Maps, Groups, Images and shopping. Gmail and Checkout are excluded because they need a login [26:24].
- **Speaker Claim:** The proxy keeps a pool of identities. Each identity is a set of HTTP headers, which the speaker calls a browser fingerprint, plus a cookie issued by Google. For each request, "one of these identities is randomly chosen from the pool" [26:24].
- **Speaker Claim:** The proxy strips the user's identifying data from the request, adds the identity's data, forwards the request to Google, and returns the response to the user. The speaker says "your traffic does not come from your IP address" [27:09].
- **Speaker Claim:** For Google search, which has SSL, the client fetches cookies from the proxy and then sets up SSL directly to Google. The proxy can then pass cookies but cannot read the request [27:57].
- **Extractor Note:** The speaker says the "Google sharing" domain is "Google sharing. net" in the captions. The domain is not given in full in this transcript.

**Off-the-Record style key exchange (speaker's description):**
- **Speaker Claim:** Each conversation starts with an ephemeral key exchange. The long-term key signs only the ephemeral exchanges and never encrypts data [35:37].
- **Speaker Claim:** Each message carries one half of a new key exchange. The old key material is discarded, so a later compromise cannot decrypt earlier traffic [35:37].
- **Speaker Claim:** Messages use a session key for encryption and a MAC key derived from it. When the session key rolls forward, the old MAC keys can be published, which makes the messages deniable [36:23].

**RedPhone and TextSecure (speaker's projects):**
- **Speaker Claim:** RedPhone is an encrypted voice app for mobile devices. It uses VoIP for voice but sends signaling over SMS, not a SIP server [37:09][38:43].
- **Speaker Claim:** Addressing uses the normal phone number, so no VoIP account or server is needed [39:30].
- **Speaker Claim:** Security uses ZRTP, which the speaker says Philip Zimmerman developed. The app derives a short authentication string (SAS) from the ephemeral key material. Users read the words aloud to check for a man in the middle [39:30][40:16].
- **Speaker Claim:** TextSecure is an encrypted SMS replacement. It uses an OTR-derived protocol and rolls the keys forward with each message [41:01][41:49].

## Failure Interleavings

- **Speaker Claim:** In the PGP model, if Bob's public key is compromised, all earlier traffic can be decrypted, because someone could record traffic now and wait [34:04].
- **Speaker Claim:** He says this means "one key compromise affects all previous correspondents" and that the secrecy of your messages depends on the practices of the people you talk to [34:04].
- **Speaker Claim:** PGP gives authenticity without deniability. A signed email proves authorship to everyone [34:52].
- **Speaker Claim:** Key escrow became key disclosure. Under a law such as RIPA, as the speaker names it, a person must give up a key on request or go to jail [32:32].
- **Speaker Claim:** The Aurora attacks on Google were, he says, partly about intercept systems. Other eavesdroppers tried to gain access to those systems [24:52].
- **Speaker Claim:** Google's dashboard only shows some of the data it holds. Controlling privacy in it requires a logged-in session and a cookie [24:06].
- **Extractor Note:** The speaker does not say how often the identity pool is refreshed, or what happens when a Google cookie in the pool is blocked or expires. Not established by this source.

## Boundary Conditions

- **Speaker Claim:** Google sharing does not cover services that need login, such as Gmail and Checkout [26:24].
- **Speaker Claim:** SSL protection is only available for Google search. He says none of the other services, such as Maps, shopping, groups or images, were SSL protected at that time [27:09].
- **Speaker Claim:** Face Cloak works only between friends who both run the add-on. The encrypted text is shown only if the friend's add-on decrypts it [29:30].
- **Speaker Claim:** Face Cloak works on Facebook as the speaker describes it, and he suggests it might apply to Twitter [29:30][30:15].
- **Speaker Claim:** Google sharing has been active for about 6 months and has about 880,000 users [28:43]. These are the speaker's own figures and are not checked in the talk.
- **Speaker Claim:** RedPhone's SAS check depends on users reading the words aloud, which means the check is only done when users do it [40:16].
- **Extractor Note:** The speaker says that the Google analytics block depends on whether the page needs a generic function, not on a tracker list. The boundary of that dependency is not stated. Not established by this source.

## Actionable Diagnostics

- **Speaker Claim:** Google sharing shows a status in the bottom right corner that says it is enabled [27:57]. An engineer can check that status to confirm whether the proxy path is active.
- **Speaker Claim:** To check a call for a man in the middle, both users read the two SAS words aloud. If the words differ, the key material differs [40:16].
- **Speaker Claim:** To test for past-traffic exposure, check whether the protocol rolls keys forward. A single long-term key compromise affects all previous messages in PGP-style schemes [34:04][35:37].
- **Extractor Note:** To test the JavaScript dependency the speaker describes, block the analytics script on a test page and see whether the core page function breaks [15:37][16:24].

## Timestamped Evidence Ledger

| # | Timestamp | Claim | Verbatim snippet |
|---|-----------|-------|------------------|
| 1 | [04:40] | The proposed master key would let the government decrypt traffic | "the government would have like the equivalent of a master key which they could then use to decrypt anything" |
| 2 | [04:40] | Information is copied when shared, unlike a physical object | "every time I share information uh I'm copying it" |
| 3 | [06:58] | Laws limiting cryptography export were repealed in 2000 | "when suddenly the Clinton Administration repealed all of the significant laws" |
| 4 | [07:44] | Speaker says surveillance and privacy have moved to opposite extremes | "surveillance is probably at an all-time high while privacy is probably at an" |
| 5 | [09:18] | A phone is a tracking device, and the difference from a government device is choice | "a mobile phone is just a a tracking device that reports your realtime position" |
| 6 | [15:37] | Blocking the Google analytics script also breaks page functions | "if you block the Google analytics JavaScript you don't just break Google analytics" |
| 7 | [25:38] | Google sharing has two parts: a browser add-on and a proxy | "it's a two-part system it's a Firefox add-on as well as a custom proxy server" |
| 8 | [26:24] | The proxy picks a random identity from a pool for each request | "every time a request comes in uh one of these identities is randomly chosen from the pool" |
| 9 | [29:30] | Face Cloak encrypts text so Facebook never receives the data | "everything appears as normal to everybody in your friends group but Facebook never gets the data" |
| 10 | [34:04] | One compromised long-term key exposes all earlier conversations in PGP | "the first thing that they note is that one key compromise affects all previous correspondents" |

## Failure Modes & Boundary Conditions

- **Speaker Claim:** Google sharing stops applying to logged-in services, such as Gmail and Checkout [26:24].
- **Speaker Claim:** SSL covers only the search path in the speaker's account. Other Google paths can still be read by the proxy [27:09][27:57].
- **Speaker Claim:** Key compromise in a PGP-style model exposes all earlier traffic [34:04].
- **Speaker Claim:** Key disclosure law means a person can be jailed for refusing to give up a key [32:32].
- **Speaker Claim:** VoIP on mobile breaks when the connection drops and when the device must stay awake to hold the connection [37:56][38:43].
- **Extractor Note:** The talk gives no test data, no failure rate and no load figure for the proxy. Not established by this source.
