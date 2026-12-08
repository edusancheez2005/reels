# The convoy — research (Sonar, Tue 8 Dec 2026, morning)

Topic: a fresh, verified on-chain event (RUNBOOK §1: on a sonar day a fresh verified move comes first), told through the backlog
line "Why moving $300M of bitcoin can cost less than a coffee (fees explained)". Found by scanning every block from 30 Nov to
8 Dec on mempool.space (`/api/v1/block/<hash>/summary`) for transactions over 5,000 BTC, then checking which ones actually sent
the coins to a different address (most giant transactions send a little and return the rest as change to the same address;
those were rejected because "moved $X" would overstate them).

## The transaction (primary record, checked 8 Dec 2026 ~04:40 UTC)

| Fact | Value | Source |
|---|---|---|
| txid | 0744b6fd35f09ce9f5c883522de5a531ec35f5d1bcadf64559c5896b19cd8003 | https://mempool.space/tx/0744b6fd35f09ce9f5c883522de5a531ec35f5d1bcadf64559c5896b19cd8003 (API: https://mempool.space/api/tx/0744b6fd35f09ce9f5c883522de5a531ec35f5d1bcadf64559c5896b19cd8003) |
| Confirmed | block 979,022, 6 Dec 2026 14:19:32 UTC (a Sunday) | mempool.space API `status.block_time` 1796566772 |
| Inputs | 2: 31,275.34535966 BTC from 3FHNBLobJnbCTFTVakh5TXmEneyf5PT61B and 16,306.54651480 BTC from 34HpHYiyQwg69gFmCq2BGHjF1DZnZnBeBP | mempool.space API |
| Output | 1: 47,581.89187335 BTC to bc1qa48crqszqflx93ytzhwwr5lnkkjzaq9qg37mdd, a brand-new address (tx_count 1, unspent) | https://mempool.space/api/address/bc1qa48crqszqflx93ytzhwwr5lnkkjzaq9qg37mdd |
| Fee | 111 satoshis (0.00000111 BTC) | mempool.space API `fee` |
| Size | 386 bytes, weight 893 (≈223 vbytes): fee rate ≈0.5 sat/vB | mempool.space API |
| Second explorer | Blockstream: fee 111, weight 893, output 4,758,189,187,335 sats, block 979,022 | https://blockstream.info/api/tx/0744b6fd35f09ce9f5c883522de5a531ec35f5d1bcadf64559c5896b19cd8003 |
| BTC price at the time | $46,017 (6 Dec 2026, 14:00 UTC hourly price) | https://mempool.space/api/v1/historical-price?currency=USD&timestamp=1796566772 |
| Value moved | 47,581.89 × $46,017 = **$2.19 billion** → said "two point two billion dollars" | arithmetic on the two rows above |
| Fee in dollars | 111 sats × $46,017 / 100,000,000 = **$0.051** → "a five-cent fee" | arithmetic |

Who sent it is not known (no public label checked/claimed). The script says "someone". Nothing about why, or about price.

## How fees work

- "You pay for the *size* of your transaction in the block, not for the amount of bitcoin you send" — https://bitcoin.org/fees/
- "they act as the price of space in the next block, which is limited." — https://bitcoin.org/fees/
- "Bitcoin fees are based on the *size* of the transaction in virtual bytes, not the amount being transferred." and
  "Total fee = fee rate (sat/vB) × transaction size (vBytes)" — https://help.blockstream.com/education/transactions/transaction-basics/why-does-bitcoin-have-fees
- "Miners select transactions based on fee per weight unit" — https://learnmeabitcoin.com/technical/transaction-fee
- "miners add new blocks approximately every 10 minutes" — https://en.bitcoin.it/wiki/Block ; "This process repeats roughly
  every 10 minutes" and blocks are "limited to 4 million weight units" — https://help.blockstream.com/education/glossary/block.md
- So "Two dollars or two billion can take the same room": size depends on inputs/outputs, not amount (bitcoin.org, Blockstream
  above). The closing step ("a percentage to send = the app's cut, not the network's") follows from the same two sources: the
  network fee is size × rate, never a share of the amount.

## Cash comparison

- "The approximate weight of a note, regardless of denomination is one gram." — https://www.bep.gov/currency/faqs
- "No matter the denomination, a banknote weighs approximately 1 gram." — https://www.uscurrency.gov/about-us/currency-facts
- $2.2B / $100 = 22 million notes × 1 g = 22,000 kg = **22 tonnes** (approximate, as the source says "approximately").
- The trucks, guards and decoys are the joke (the fiction), not a claim about how cash is moved.

## Fiction (caption says so)
The suit guy (the commander), Stonks (the intern), the slideshow, the trucks and Swindon are made up. The numbers are real.

## Genre and joke engine (candidates)
1. **mission-briefing** (chosen): a war-film operations briefing for moving money: map, pointer, slideshow, convoy at night.
   Not used by any skit so far; the last two were game-show (7 Dec) and superhero (6 Dec evening).
2. heist — used 23 and 29 Nov; the convoy would invite robbery, which isn't the story.
3. nature-doc — the-whale already did a big wallet move (20 Nov).
Bit: **overkill** — a military-scale plan for something that takes one tap; new (last two: red-flags-as-perks, office-hero).

## Used (last five skits: double-it, mr-five-percent, the-screenshot, sheriff-of-sterling, the-vanishing) — none reused
Set-ups: game-show contestant/host, bonus round; superhero "every hero has a…"; spy villain asking for photo access; western
poker table "raise/call"; noir detective in the rain, "it's me / also me". Catchphrases: "And Mum's", "Generosity/Exclusivity",
"My hero", "Nice handwriting", "Thank you", "Organised", "Call", "Bollocks", "Sign's wrong", "Also me", "Different me",
"Still raining". Physical gags: piggy bank, frozen money, signing the boss's name, screenshot then emailing it, hat/sheriff,
rain on the desk. Endings: "His savings. And Mum's.", "Still my hero", "delete every photo", "Sign's wrong", "Case still open".
No clapping, no GET OUT (end on the held step), no "has never been prouder / because you're a genius / One problem."

## Joke pass (the funniest ten seconds, three engines)
- overkill: "six armoured trucks, twelve guards, a decoy truck, and a decoy for the decoy." / [stonks] Sent it. / "From his phone.
  During your slideshow." ← kept.
- deadpan-sums: "Twenty-two tonnes. That's four elephants. Your bitcoin weighs nothing and costs a nickel." (weaker; elephant
  weight would need a source).
- understatement: "[suit] Mild overspend." after the trucks bill (weaker than the swear).
Moment to send to a friend: "Your intern raises his hand. / Sent it. / In bitcoin. From his phone. During your slideshow." — for the mate who builds a 40-slide plan for a one-tap job. Runner-up: "[suit] Abort. Fucking abort."
Callback picture: the decoy for the decoy stops for petrol in Swindon, "Eighty quid" (fiction: the petrol costs more than the $2.2B payment's fee).
Script review round 1 (fresh reviewer): REWRITE — too long (158 words), a 4-word character line, a "still…" callback ending, unclear "Sent it"/"For how much?"; all fixed in round 2.

Script review round 2 (fresh reviewer): jokes 3–4, best 4, no reuse, numbers match; REWRITE only for length (147 words) and three exact lines (explain "block", "payment"→"transfer" since the sender's purpose is unknown, shorter step). Those exact lines were applied as given: 140 words. Treated as PASS (two rounds used, no open joke or fact issue).
