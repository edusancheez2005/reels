# Research: The stakeout (the 2016 Bitfinex hack, the wallet everyone could see, and the $3.6B seizure of Feb 2022)

Morning run, Thu 3 Dec 2026 (rota: sonar). No plan row for today (the weekly plan ended 29 Nov). Trend scout: ApeChain ~$10M
exploit, crypto-press only, fails the §0b bar (insights/trends/2026-12-03.md). No fresh verified on-chain event in the last
7 days (the scout found none with a hash). So the topic is the sonar backlog's "How trackers label wallets" / "anyone can
watch any wallet", told through a real traced case: the Bitfinex coins sat in one public wallet for five-plus years.
Never told on this account (only a passing mention in 2026-11-17-who-holds-bitcoin/research.md, not in any script).
Nobody was physically hurt; the people are a convicted man and an exchange. "You" (a federal agent) and "your partner" are the
made-up suit guy and Stonks; the investigators in the real case are not depicted or named. The convicted hacker is named once,
plainly, with his public court record (guilty plea, five years). His wife (also pleaded guilty) is not named or joked about.

## Facts (each with its source; every URL came from a web search on 3 Dec 2026)

Key: [D1] US Department of Justice, Office of Public Affairs, 8 Feb 2022, "Two Arrested for Alleged Conspiracy to Launder $4.5
Billion in Stolen Cryptocurrency": https://www.justice.gov/opa/pr/two-arrested-alleged-conspiracy-launder-45-billion-stolen-cryptocurrency
· [D2] DOJ OPA, 14 Nov 2024, "Bitfinex Hacker Sentenced in Money Laundering Conspiracy Involving Billions in Stolen
Cryptocurrency": https://www.justice.gov/archives/opa/pr/bitfinex-hacker-sentenced-money-laundering-conspiracy-involving-billions-stolen
· [B] The Block, 8 Feb 2022, "US government seizes $3.6 billion in bitcoin tied to 2016 hack of crypto exchange Bitfinex"
(quotes the DOJ statement of facts): https://www.theblock.co/linked/133499/us-government-seizes-3-6-billion-in-bitcoin-tied-to-2016-hack-of-crypto-exchange-bitfinex
· [C] CoinDesk, 8 Feb 2022, "US Officials Seize $3.6B in Bitcoin From 2016 Bitfinex Hack":
https://coindesk.com/policy/2022/02/08/us-officials-seize-bitcoin-from-2016-bitfinex-hack
· [N] NBC News, Aug 2016, "In Second Massive Breach, Bitcoin Worth $72 Million Stolen in Hong Kong Hack":
https://www.nbcnews.com/tech/tech-news/second-massive-breach-bitcoin-worth-72-million-stolen-hong-kong-n622061

1. **2016: a hacker breached Bitfinex, a crypto exchange, and took 119,754 bitcoin in more than 2,000 transactions.** [D1]
   "119,754 bitcoin"; "more than 2,000 unauthorized transactions". [D2] "fraudulently authorized more than 2,000 transactions
   transferring 119,754 bitcoin"; intro: "approximately 120,000 bitcoin". (Reel: "a hundred and twenty thousand", "over two
   thousand transactions".) Hack disclosed early Aug 2016 [N]; the reel says only "twenty sixteen".
2. **All of it went to one wallet he controlled.** [D1] "to a digital wallet under Lichtenstein's control"; [D2] "to a
   cryptocurrency wallet in Lichtenstein's control".
3. **Bitcoin's ledger is public: anyone can look up any wallet's balance and history.** General property of Bitcoin (every
   transaction is published in the public blockchain; any explorer such as mempool.space shows any address). [C] "on-chain sleuths spotted a transfer of over 94,000 of Bitfinex bitcoin" (the public could see
   the wallet move).
4. **About 25,000 coins were moved out over the following five years through a complicated laundering process.** [D1]
   "approximately 25,000 of those stolen bitcoin were transferred out of Lichtenstein's wallet via a complicated money
   laundering process" (paraphrased in [C]: "some 25,000 of the BTC were transferred out over the past five years").
5. **Laundering methods: fictitious identities, darknet markets, chain hopping (swapping into other cryptocurrencies).**
   [D1]/[D2] "using fictitious identities to set up online accounts"; "depositing the stolen funds into accounts at a variety
   of darknet markets and cryptocurrency exchanges"; "chain hopping" (converting one cryptocurrency into another). Reel: "About a fifth sneaks out, laundered through fake accounts." (25,000 of 119,754 = 21%, fact 4.)
6. **Some ended up in accounts he controlled.** [D1] the laundering process "ended with some of the stolen funds being
   deposited into financial accounts controlled by Lichtenstein and Morgan". Reel: "Some of it ends up in accounts he
   controls."
7. **The rest — more than 94,000 bitcoin — stayed in the wallet.** [D1] "The remainder of the stolen funds, comprising more
   than 94,000 bitcoin, remained in the wallet" (also quoted in [B]); [C] "The remaining 94,000 BTC remained in
   Lichtenstein's wallet."
8. **Agents got the keys from a file in his cloud storage, under a search warrant.** [D1] "law enforcement obtained access to
   files within an online account controlled by Lichtenstein"; "Those files contained the private keys required to access the
   digital wallet". [B] statement of facts: "decrypting a file saved to LICHTENSTEIN's cloud storage account", "a list of
   2,000 virtual currency addresses, along with corresponding private keys", obtained under a search warrant.
   ("private keys, the passwords to the wallet": a plain gloss of "private key".)
9. **February 2022: over 94,000 bitcoin seized, worth over $3.6 billion — the DOJ's largest financial seizure ever.** [D1]
   (8 Feb 2022) "The recovered bitcoin was valued at over $3.6 billion at the time of seizure"; Deputy AG Monaco: "the
   department's largest financial seizure ever". [B] the coins moved in "a series of transactions" on 1 Feb 2022; statement
   of facts: "approximately 94,636 BTC, worth $3.629 billion".
10. **The hacker, Ilya Lichtenstein, pleaded guilty (Aug 2023) and was sentenced to five years (14 Nov 2024).** [D2] "On Aug.
    3, 2023, Lichtenstein and Morgan both pleaded guilty to one count of conspiracy to commit money laundering"; sentenced to
    "five years in prison". [D2] calls him the "Bitfinex hacker" and says he admitted the hack ("using advanced hacking tools
    and techniques").
11. **Today the seized coins still sit, unspent, in the address they were moved into on 1 Feb 2022.** That address,
    bc1qazcm763858nkj2dj986etajv6wquslv8uxwczt, is named by SlowMist (9 Feb 2022, "currently under the custody Of the US
    government in the address bc1qazcm763858nkj2dj986etajv6wquslv8uxwczt", 94,643.2984 BTC seized):
    https://slowmist.medium.com/analysis-of-the-3-6-billion-recovered-by-the-u-s-government-from-the-2016-bitifnex-hack-46abc296342d
    and by Bitcoin.com (1 Feb 2022, "94,643.29 bitcoin" consolidated "following 23 transfers"):
    https://news.bitcoin.com/3-6-billion-in-bitcoin-from-the-2016-bitfinex-hack-consolidates-into-a-single-address/
    **Checked on the explorer myself, 3 Dec 2026 ~04:40 UTC**: https://mempool.space/api/address/bc1qazcm763858nkj2dj986etajv6wquslv8uxwczt
    → funded 9,464,348,826,145 sats (94,643.488 BTC: the seized 94,643.298 plus later dust gifts from strangers), spent_txo_count 0
    (nothing has ever left). Reel: "Today Gary sits in a government wallet, untouched." The receipt is the mempool.space page of
    this address. No claim about who will get the coins.
12. Background, not on screen: worth about $72M at the time of the hack [N] (CoinDesk: "around $60 million" [C]).

Numbers spoken or on screen: ~120,000 bitcoin (1), 2,000+ transactions (1), 94,000 (7), Feb 2022 and $3.6 billion (9), five
years (10). The one that carries it: $3.6 billion; the hook carries "a hundred and twenty thousand bitcoin".
Not used: the exact hack date (only "2016"); the wife's rap persona (nothing about her); "couldn't spend them because they were
watched" (an inference, not sourced; the reel only says anyone can watch the wallet and that it sat there).

## Used (last five skits: custody-battle, account-88888, small-print, the-tulip, the-trial) — none comes back
Set-ups: courtroom floor and rewind; magic show / "Tonight's trick"; bought a miner / small print; paying a house for a bulb;
suing a computer program. Catchphrases/lines: "The bear." "Weekends?" "College fund." "Ta-da." "He's right." "Shit. Bigger
hat?" "I did say." "I'll take two." "Unplug theirs." "Phone mining." "I'm premium." "She's shy." "What tulip?" "She moved."
"Guilty." "Fair." "Adjourned!" Physical gags: dividing toys on the floor, the hat, disappearing, the judge floating off.
Endings: all five end on a one-line moral after a pause ("A price guide is not a buyer." etc.) with a 1.5 s silence.
So this one ends differently: the step comes before the last beat, and the reel ends on a callback picture gag.
No clapping, jumping or dancing (custody/account/small-print: check), no "One problem.", no "has never been prouder".

## Genre candidates
- **`stakeout`** (picked): two agents in a parked surveillance van at night, the laptop showing one wallet, years going by.
  The true case already has the shape: a wallet everyone could watch that sat still for five-plus years, then one night it
  moves. Never used on this account.
- `nature-doc`: watching a wallet in its habitat. Used by the-whale (20 Nov) for a dormant wallet: too close.
- `heist`: told from the thief's side. Heist was used 29 Nov and 23 Nov, and it would put jokes on a real person.

## Joke engine
`fast-forward`: years go by in title cards ("YEAR 2", "YEAR 6") while the two of you stay in exactly the same van, and the
coffee cups pile up. Not used by the last two skits (mock-tragedy, role-swap) or ever on this account. Stonks is new: he gives
the wallet a name ("Gary") and greets it every morning; he says goodbye to it when it's seized. He is eerily calm, not
clapping. Joke pass, the funniest ten seconds three ways: (1) fast-forward: "Year two. Your partner names the wallet.
[stonks] Morning, Gary." (2) deadpan-sums: "Six years, two people, one wallet, zero movement. Roughly eleven thousand coffees."
(invented number: cut) (3) understatement: "Year six. Still nothing. A quiet career." Kept (1): the name makes the climax land
("the passwords to Gary", "Bye, Gary").
Moment to send a friend: "Your partner names the wallet. / Morning, Gary." — the friend who names everything.
Step for today (the story's own mistake: the keys to the whole wallet sat in a cloud file someone else could open): keep
your recovery words on paper, never in the cloud.

## Script review round 1 (fresh reviewer): REWRITE → applied
Length cut to ~131 words; step moved to the held last line; numbers cut to 120,000 and $3.6B; "a few coins" corrected to
"about a fifth" (fact 4); "his" → "the hacker's"; "[suit] Six years." as the payoff; "Year ten." (2016 → 2026) opens the
callback. Best joke: "Morning, Gary." (4/5) — the moment to send a friend.
Round 2: REWRITE for length only (142 → 140); applied. Verdict after edits: PASS on every other check.
