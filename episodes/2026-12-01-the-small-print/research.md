# The small print — research (Tue 1 Dec 2026, morning)

Channel: sonar (rota Tuesday; no plan row for 1 Dec: the plan for 30 Nov–6 Dec isn't written). Format: skit. Genre: infomercial.
Bit: fine-print (the narrator calmly reads the small print / does the arithmetic nobody wants done). topic_source: plan (the
rota/backlog default; the morning scout's pick did not clear §0b, see insights/trends/2026-12-01.md).
Topic origin: backlog/skits.md "The gym" (mining in plain words, no price talk), retold as an infomercial with today's live
network numbers as the on-chain receipt (Sonar fit). Checked 1 Dec 2026, 03:50–04:40 London. Every URL came from a web search
(mempool.space API: docs page https://mempool.space/api found by search).

## Facts (every on-screen claim comes from here)

1. **Mining in plain words: about every ten minutes one machine finds a valid block and adds the next batch of payments; any
   single guess has the same chance of winning.**
   - Bitcoin Wiki, "Difficulty": "Valid blocks must have a hash below this target"; difficulty changes "Every 2016 blocks";
     "Any one grinding of the hash stands the same chance of 'winning' as any other. The numbers game is…" https://en.bitcoin.it/Difficulty
   - Last 7 days: 958 blocks found (mempool.space /api/v1/mining/pools/1w, read 1 Dec 2026 ~04:00 UTC) = 958 / (7×24×6=1008)
     → one block every ~10.5 minutes ("every ten minutes or so").
2. **The prize: about three new bitcoin per block (3.125 BTC since the April 2024 halving, plus fees).**
   - The Block, "Bitcoin ushers in fourth halving as miners' block subsidy reward drops to 3.125 BTC" (block 840,000, April 2024).
     https://www.theblock.co/post/289875/bitcoin-ushers-in-fourth-halving
   - Today's blocks (mempool.space /api/v1/blocks, 1 Dec 2026): 978274 reward 3.139 BTC (OCEAN, 03:09:53 UTC), 978273 3.149 BTC
     (MARA Pool), 978272 3.169 BTC (F2Pool). Voice: "about three new bitcoin" (3.125 new + fees).
3. **"Your box": a Bitmain Antminer S21 does 200 TH/s (200 trillion guesses a second) at 3,500 W.**
   - Bitmain support, "S21, Specifications": "Hashrate, TH/s | 200"; "power on wall@25℃, Watt | 3500".
     https://support.bitmain.com/hc/en-us/articles/23794895251609-S21-Specification
   - asicminervalue, Antminer S21 200Th: release Feb 2024, 200Th/s, 3500W, noise 75 dB. https://www.asicminervalue.com/miners/bitmain/antminer-s21-200th
   - The box is never named on screen (no brand); "a bitcoin miner" / "your box".
4. **The rest of the world: ~963 EH/s, about five million times one box.**
   - mempool.space /api/v1/mining/hashrate/1w (1 Dec 2026): currentHashrate 963.46 EH/s, currentDifficulty 145,088,938,867,954.
   - 963.46e18 / 200e12 = 4.82 million → "five million times more" (rounded; "nearly five million" would be exact; see script).
5. **THE NUMBER: on average one block every ~100 years for one box.**
   - Bitcoin Wiki "Difficulty", "How soon might I expect to generate a block?": "time = difficulty * 2**32 / hashrate".
   - 145,088,938,867,954 × 2^32 / 200e12 = 3.116e9 s = 98.7 years (our arithmetic, today's difficulty). Cross-check from hashrate
     share: 52,560 blocks/yr × 200e12/963.46e18 = 0.0109 blocks/yr → 1 per ~92 years. Voice/tag: "once every hundred years" /
     "1 win per ~100 yrs" (an average; difficulty moves every 2016 blocks).
6. **It loses money at ordinary electricity prices: about $3 a day today.**
   - asicminervalue (fact 3), live data "last updated December 1, 2026 (UTC)": daily profit about −$3.09 at $0.10/kWh.
   - Our cross-check: 3.5 kW × 24 h × $0.10 = $8.40/day power; revenue 144 blocks/day × 200e12/963.46e18 × 3.14 BTC = 0.0000939
     BTC/day ≈ $5.5 at ~$59,000/BTC (CoinDesk live blog 30 Nov 2026: bitcoin "holds near $59,000"
     https://www.coindesk.com/tech/2026/11/30/live-news-tech-futures-rise-premarket-as-bitcoin-holds-near-usd59-000) → ≈ −$2.9/day.
     Voice: "today, at ten cents a unit, it loses about three dollars a day." A present-day figure with its date; no forecast.
7. **Real miners join pools that split the prize by work done.**
   - Bitcoin Wiki, "Pooled mining": "multiple generating clients contribute to the generation of a block, and then split the block
     reward according the contributed processing power." https://en.bitcoin.it/Pooled_mining
   - mempool.space pools, last week: Foundry USA 253 of 958 blocks, AntPool 214, F2Pool 156 (not voiced).
8. **The phone apps: in 2021 Trend Micro found eight fake "cloud mining" apps on Google Play; none mined anything; the "mining"
   was a counter; they made money from ads, subscriptions (~$15/month) and paid upgrades; Google removed them.**
   - Trend Micro, "Fake Cryptocurrency Mining Apps Trick Victims Into Watching Ads, Paying for Subscription Service" (Cifer Fang,
     18 Aug 2021): "We recently discovered eight deceptive mobile apps that masquerade as cryptocurrency cloud mining
     applications"; "confirmed that they did not have any cryptocurrency-mining behaviour"; fake mining "carried out via a local
     mining simulation module that includes a counter and some random functions"; "trick victims into watching ads, paying for
     subscription services that have an average monthly fee of US$15"; "the apps have been promptly removed from the Play Store";
     "affected more than 4,500 users globally from July 2020 to July 2021".
     https://www.trendmicro.com/en_gb/research/21/h/fake-cryptocurrency-mining-apps-trick-victims-into-watching-ads-.html
   - Cointelegraph, "Google bans 8 deceptive crypto apps from Play Store" (second outlet, from the same search).
     https://cointelegraph.com/news/google-bans-8-deceptive-crypto-apps-from-play-store
9. **The receipt: this morning's block on mempool.space** — block 978,274, mined by OCEAN at 03:09:53 UTC, 1 Dec 2026, 1,026
   transactions, reward 3.139 BTC. https://mempool.space/block/00000000000000000000f47d182334a5c882f7dbc22feb343d718d8a8a225cc9

One number carries it: once every hundred years. Second: about three dollars a day. ("Two hundred trillion" and "five million
times" are the comparison that makes the hundred years make sense; "three new bitcoin" is the prize.)

## Fiction (said in the caption)
"You", the spare-room miner, the friend and his phone app are made up. The suit guy and Stonks are made up. The numbers are real
(today's network, a real machine's spec sheet, a real 2021 security report). No real person is named.

## Used (last five skits: the-tulip, the-trial, the-silver-brothers, overboard, the-burger-index) — none of it comes back
- the-tulip: price of a house for a bulb; "She's shy" / "She moved"; virus stripes; "What tulip?"; "Money legends are fun. Check who wrote them."
- the-trial: suing a program; Stonks as judge "Guilty." / "Adjourned!"; "We haven't started."; the court floats off; "Code is law".
- the-silver-brothers: heist crew list; "One more." loop; "Nearly done."; "That's what an inside man is for."; rulebook ending.
- overboard: hour-by-hour false alarms; "It's ringing!"; "Mine's my wallpaper."; "real fucking alarm"; "Find your twelve words today."
- the-burger-index: game show, Stonks buzzing "Burger"; wrong answers.
- Also avoided: clapping (none in this skit), "has never been prouder", "still clapping", "because you're a genius", "One problem.",
  GET OUT (not this time: the ending is the step), "Stonks!".

## Genres considered
- infomercial (chosen): a bright TV-shopping set selling "your own bitcoin miner", and the narrator is the small-print voice
  that calmly reads out what the advert left out. New genre on this account; the place (a pink/teal studio with a podium, a
  glowing box, a price card) differs from the trial's courtroom and the tulip's period set.
- sports (training montage, backlog "The gym"): rejected — sports and play-by-play used 24 Nov; the montage would need lots of text.
- nature-doc (watching miners in their habitat): rejected — the-whale used nature-doc on 20 Nov.

## Joke pass (rule f) — the funniest ten seconds, three ways
- fine-print (kept): "The small print: on average, it wins once every hundred years." / [suit] I'm patient. / "Your
  great-grandchildren should be there for it."
- escalation: one box, then ten boxes, then the garden shed — dropped (needs extra numbers).
- argues-back: the suit guy argues with the narrator about the odds — dropped (argues-back used 21 Nov; weaker).
- Send-to-a-friend moment: Stonks "mining" on his phone — the number going up is a counter, and he's paying for premium. Everyone
  has a friend with a "free bitcoin mining" app.

## Step (crypto/sonar morning test: a concrete step, said and shown on a held last frame)
"Never pay an app to mine bitcoin on your phone." (fact 8)

## Script review
- Round 1 (fresh agent): REWRITE — "I'm patient"/"Rigged" weak (2/5), "researchers checked eight apps" overstated the report, a
  stack of figures, swear-as-a-habit ("Bollocks" would be the third flat swear in four skits), ending didn't call back, several
  replay lines (adds to what? it = which? ten cents per what? who's the friend? which number? they = researchers?). All applied.
- Round 2 (fresh agent): REWRITE — jokes pass (best 4: "I'll take two"/"Bring the grandkids", "Unplug theirs", "I'm premium";
  send-to-a-friend: Stonks paying premium for a counter); three replay lines (pools line led nowhere, who is Trend Micro, dropped
  word in the ending) and "Lovely" (2) → "Free heating". Applied its exact lines (max 2 rounds reached; all points addressed).
  "Even pooled": asicminervalue's daily figure is expected (average) revenue, i.e. what a pool pays out over time, minus power.
  "Free heating": a miner turns its 3,500 W into heat (fact 3); a joke, not a claim about savings.
