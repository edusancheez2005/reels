# The warning: NSA + eight tech giants say AI found something that weakens today's encryption; bitcoin drops ~11%

Episode 2026-12-03-the-warning · channel crypto · topic_source: breaking (midday scout #1, checked against the §0b bar:
insights/trends/2026-12-03.md "## Midday decision").
Researched 3 Dec 2026, 11:45–12:15 London. Every URL came from a web search this run (or was linked from a page a search led
to). Pages were read through the fetch agent. The primary government pages (nsa.gov, cisa.gov) and the OpenAI-hosted joint
statement could not be fetched in this unattended run (permission not answered), so the government's words are taken from
three independent outlets that quote them (CSO Online, Euronews, CoinDesk) and Reuters. Nothing below relies on one outlet alone
except where marked.

## Facts (each used on screen or in the voice)
1. **The NSA warned that AI companies had disclosed discoveries affecting some cryptography in use today (Wed 2 Dec 2026).**
   CSO Online (3 Dec): NSA: "Frontier SI companies have engaged with the US government to responsibly disclose recent
   discoveries"; the discoveries "impact the security of some cryptographic systems currently in use"; NSA told national-security
   system operators to "immediately accelerate" the move to post-quantum cryptography. The NSA "named neither the companies nor the
   affected algorithms."
   https://www.csoonline.com/article/4256210/nsa-urges-immediate-post-quantum-shift-after-ai-labs-report-cryptography-breakthroughs.html
   Euronews (3 Dec, 12:38 CET): the NSA "a release on Wednesday", findings from "frontier SI companies".
   https://www.euronews.com/2026/12/03/bitcoin-plunges-to-two-year-low-after-nsa-warns-ai-discoveries-threaten-cryptography
   CoinDesk (3 Dec): NSA, CISA and the White House Office of the National Cyber Director; AI companies disclosed "discoveries"
   affecting the "security of some cryptographic systems."
   https://www.coindesk.com/markets/2026/12/03/u-s-government-urges-faster-move-to-quantum-resistant-encryption-bitcoin-crashes-to-usd52-000
   Voice: "America's spy agency, the N.S.A., said A.I. companies had found something that weakens some of the codes that protect
   the internet." ("weakens" = "impact the security of"; "codes that protect the internet" = "cryptographic systems currently in
   use"; Prince/Cloudflare below names RSA and elliptic curves, which secure web traffic.)
2. **Bitcoin fell as much as 11%, to about $52,000 (3 Dec).** CoinDesk: "slumped as much as 11% since midnight UTC to $52,200,
   the lowest in eight months." Euronews: about $52,850, "down over 10% in 24 hours", "lowest level in more than two years".
   Reuters (via KFGO, Singapore dateline, earlier in the day): "dropped more than 5% to about $56,000".
   https://kfgo.com/2026/12/03/crypto-prices-sink-as-us-tech-companies-sound-quantum-security-alarm/
   On screen: "BTC −11%" and "≈ $52,000". "Lowest since" is NOT used (CoinDesk says 8 months, Euronews 2+ years: they disagree).
   Real receipt on screen: the Euronews headline "Bitcoin plunges to two-year low after NSA warns AI discoveries threaten
   cryptography" (assets/euronews.png, captured 3 Dec 11:5x London) — shown as Euronews's headline, not our claim.
3. **Eight tech companies backed it: Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI, Oracle, in their own joint
   statement, urging a move to NIST's post-quantum standards "as soon as possible".** Euronews lists the eight; CoinDesk lists the
   same eight (scout + fetch agent); Reuters: the joint statement was "also signed by Oracle and Apple."
   Euronews headline (captured: assets/euronews-bigtech.png): "Big Tech backs US call for post-quantum cryptography 'as soon as
   possible' amid AI-driven cyber threat"
   https://www.euronews.com/2026/12/03/big-tech-backs-us-call-for-post-quantum-cryptography-as-soon-as-possible-amid-ai-driven-cy
   Voice names two of them (Apple, Google).
4. **Post-quantum codes = new encryption designed to resist quantum computers; NIST published the first three standards on
   13 Aug 2024** (FIPS 203 ML-KEM, FIPS 204 ML-DSA, FIPS 205 SLH-DSA) and told admins to "begin transitioning to the new standards
   as soon as possible." https://www.nist.gov/news-events/news/2024/08/nist-releases-first-3-finalized-post-quantum-encryption-standards
   Voice: "move to new codes built to survive quantum computers, as soon as possible."
5. **Bitcoin wallets are secured by elliptic-curve cryptography (curve secp256k1); the private key makes the public key (K = k×G);
   forward is easy, backward is "effectively impossible" for classical computers.** CoinDesk explainer, 18 Apr 2026: Bitcoin
   "uses a system called elliptic curve cryptography to prove who owns what"; "your wallet uses the private key to create a digital
   signature." https://www.coindesk.com/tech/2026/04/18/how-a-quantum-computer-can-be-used-to-actually-steal-your-bitcoin-in-9-minutes
   Euronews (3 Dec): Bitcoin and Ethereum "use elliptic curve cryptography to sign transactions."
6. **Cloudflare's CEO Matthew Prince (on X, quoted by Euronews): assume "anything that uses RSA or Elliptic Curve cryptography" is
   affected; "Do not ignore this. Do not underestimate it."; "We're not doomed, the researchers have been responsible".** (Euronews.)
   Shown as a Quote card with attribution (no recreated X post). Voice: "Cloudflare's boss said to assume anything using that math is affected."
7. **What the labs found has not been made public.** CSO: NSA "named neither the companies nor the affected algorithms"; Euronews:
   "No such attack has been publicly disclosed yet." Reuters: Dmitry Savonin (Fluent): "No one has publicly disclosed what the AI
   labs actually found."
8. **The agencies: "do not present an immediate and widespread threat to that cryptography."** CSO (joint statement wording) and
   Euronews; CoinDesk: the warning was "not at bitcoin or any other cryptocurrency" — bitcoin is not named.
9. **Over $1 billion of leveraged bets on rising prices were forcibly closed within four hours (Thursday morning; CoinGlass data).**
   Euronews: "more than $1 billion (€921m) worth of leveraged bets on rising prices were forcibly closed within four hours."
   Voice: "over a billion dollars of bets on rising prices were wiped out in four hours."

## Script wording notes (round 2)
- "the government" = the joint statement from NSA, CISA and the White House ONCD (CoinDesk, CSO, Euronews); "no immediate,
  widespread threat" = "do not present an immediate and widespread threat to that cryptography" (fact 8).
- "It never even named bitcoin" = CoinDesk: the warning was "not at bitcoin or any other cryptocurrency" (fact 8).
- "borrowed bets ... forced shut" = Euronews "leveraged bets on rising prices were forcibly closed" (fact 9).
- "the password that moves your coins" = CoinDesk explainer: "your wallet uses the private key to create a digital signature"
  (fact 5); "a public key everyone can see" = the public key is shown on the blockchain when you spend (CoinDesk explainer).
- "today" = 3 Dec (CoinDesk: fall measured since midnight UTC 3 Dec); posting 3 Dec.
- "The warning asked companies to upgrade" = NSA "immediately accelerate" the move to post-quantum cryptography; industry
  statement "as soon as possible" (facts 1, 3).

## Checked and not used
- "Lowest in eight months" vs "two-year low": sources disagree; not said.
- Valsorda's reading that P-256/X25519/Ed25519 are "likely broken": speculation (CSO says the NSA has not confirmed); not used.
- 6.9M BTC with exposed public keys (CoinDesk, April): about quantum computers, not today's AI disclosure; not used.
- Political.org's "CNSA 2.0 required from 1 Jan 2027": contradicted by CSO ("no deadline beyond 'immediately'"); not used.
- Anthropic's Nov 30 research: CSO and Euronews describe it differently (four papers vs two standards); not used.
- Adam Back "nothing new" (scout only, not verified by me); not used.
- No price prediction anywhere; the reel never says where bitcoin goes next.

## Format (pick for the concept)
- **documentary** (chosen): breaking news with strong sources: real headlines as receipts, a 3D vault for the wallet lock, the key
  mechanism in an isometric world, the agencies' exact words on a card, a person reading the news for the lesson. Morning reel was a
  skit; last non-skit was `character` (Buffett), so documentary differs from both.
- breakdown: the mechanism has only one step we can actually show (key → public key); no confirmed attack chain to break down.
- object (Vault3D only): too thin for the news side of the story.

## Mechanism + surprising detail
Mechanism: your wallet's lock is one-way math (secret key → public key is easy, back is meant to be impossible). The surprise: the
warning that crashed bitcoin never named bitcoin, and nobody has said what was found.
