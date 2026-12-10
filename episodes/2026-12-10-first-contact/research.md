# First contact — research (Sonar, Thu 10 Dec 2026, morning)

Topic: backlog/sonar.md "Stablecoin mints: when $1B of new USDT appears overnight, what actually happened — hook from the latest
verified mint on-chain". Trend scout (insights/trends/2026-12-10.md): nothing clears the §0b bar, so the plan/rota (Thursday =
sonar) holds. No fresh big verified on-chain event found this week that the last 7 days hadn't covered, so the backlog line is
told through the latest verified USDT mint on Tron, found and checked on TRONSCAN's API on 10 Dec 2026 ~04:30 UTC.
(The 26 Nov "the-typo" skit already made the backlog/skits.md "typo" line, and the 8 Dec convoy did fees: both avoided.)

## The mints (primary record: TRONSCAN)

USDT on Tron: contract TR7NHqjeKQxGTCi8q8ZY4pL8otSzgjLj6t, name "Tether USD", symbol USDT, issuer THPvaUhoh2Qn2y9THCZML3H815hhFhn5YC
(https://apilist.tronscanapi.com/api/token_trc20?contract=TR7NHqjeKQxGTCi8q8ZY4pL8otSzgjLj6t).
New USDT on Tron appears as a transfer FROM the address TRONSCAN labels "Black Hole Address(0)" (T9yD14Nj9j7xAB4dbGeiX9h8unkKHxuWwb,
the zero address: tokens "from" it are newly created) to Tether's multisig TBPxhVAsuzoFnKyXtc1o2UySEydPHgATto, which passes them
to the address TRONSCAN labels "Tether Treasury" (TKHuVq1oKVruCGLvqVexFs6dawKv6fQgFs).
Listing: https://apilist.tronscanapi.com/api/token_trc20/transfers?contract_address=TR7NHqjeKQxGTCi8q8ZY4pL8otSzgjLj6t&relatedAddress=TBPxhVAsuzoFnKyXtc1o2UySEydPHgATto
(newest first; the newest mints in it are these three — no Tron mint since 21 Aug 2026 as of 10 Dec).

| # | Time (UTC) | Tx (Black Hole → TBPxh…) | Amount | Fee fields | Then → Tether Treasury |
|---|---|---|---|---|---|
| 1 | 21 Aug 2026 13:57:36, block 85,549,788 | 64ea9c58fed2f97ec7b1d374771ba04916eaf317f8505d064ee0808f8a2d557e | 1,000,000,000 USDT | fee 0, energy_fee 0, net_fee 0 | 559b7162c1e5ab926d2ac66631baede32ccc447d4003e59be067f546124616d7 (13:57:39) |
| 2 | 21 Aug 2026 14:55:09, block 85,550,939 | 24b45554e4cf2c450518e46c7b8cb9a4fb54fdb23f68ba150e8dbe2d5431f50d | 1,000,000,000 USDT | energy_fee 10.33 TRX | 22d7c5d25cfaf91290bfdf27994470988fa34c62f9510d0d365c90b491878239 (14:55:09) |
| 3 | 21 Aug 2026 14:55:12, block 85,550,940 | 8330cbe9378786736b45caeefdb0f39d321def9486ce6d40f9ad2307349a8d26 | 1,000,000,000 USDT | energy_fee 11.18 TRX | 9a0b92b66482c70b79e2b3d5a3dfa54575694be6ef96d1e7a12059cae18ae79b (14:55:15) |

Per-tx check: https://apilist.tronscanapi.com/api/transaction-info?hash=<tx> (all `contractRet: SUCCESS`; addressTag shows
"Black Hole Address(0)" and "Tether Treasury"). Explorer page for the receipt: https://tronscan.org/#/transaction/64ea9c58fed2f97ec7b1d374771ba04916eaf317f8505d064ee0808f8a2d557e
→ Script: "a billion dollars ... Then twice more, in under an hour" (13:57:36 → 14:55:12 = 57.6 min). "Three billion" = 3 × 1B.
Earlier pattern (same listing): 1B Tron mints on 2 Dec 2025, 8 Dec 2025, 30 Dec 2025, 9 Jan, 20 Jan, 4 Feb, 6 Feb, 11 Mar, 30 Apr,
4 May, 11 May, 9 Jul, 10 Aug 2026; and on 16 Sep 2025 2B went the other way (Treasury → black hole, i.e. destroyed).
USDT on Tron today: total supply 94,171,371,018 USDT; 77.2M holders (TRONSCAN token API above, 10 Dec 2026). Not used in the voice.

## What a mint is (Tether's own words, and explainers)

- Paolo Ardoino (Tether's CEO, as Cointelegraph calls him in https://cointelegraph.com/news/tether-1-billion-usdt-inventory-replenish ; "Tether's boss" in the voice), X post quoted 26 Dec 2023: "1B USDt inventory replenish on Ethereum Network. Note this is an authorized
  but not issued transaction, meaning that this amount will be used as inventory for next period issuance requests and chain swaps"
  — https://ibtimes.com/tether-made-similar-move-september-3721231 ; also https://cointelegraph.com/news/tether-1-billion-usdt-inventory-replenish
  and https://cryptoslate.com/tether-mints-1b-new-non-circulating-usdt-to-replenish-inventory/ ("restocking supplies in anticipation of customer demand").
- Same pattern on Tron, Sept 2023: "PSA: 1B USDt inventory replenish on Tron Network." — ibtimes (above);
  Cointelegraph/Investing: the USDT "would be used as inventory to 'replenish' the Tron network" —
  https://www.investing.com/news/cryptocurrency-news/tether-authorizes-1b-usdt-to-replenish-tron-network-3177581
- Nov 2024 Tron mint "authorized but not issued", tokens "remain in the company's inventory until a new issuance request is made";
  mint paid no fees — https://cointelegraph.com/news/tether-mints-1-billion-usdt-tron-pays-zero-fees-arkham
- Chain swap = "a process traders use to transfer digital assets from one blockchain to another" —
  https://cointelegraph.com/news/tether-billion-usdt-mint-on-ethereum-for-chain-swaps (June 2023)
- Issuance: "USDt tokens are issued by Tether Limited when equivalent fiat reserves are deposited into their accounts"; "pegged to
  the US dollar at a 1:1 ratio" — https://cointelegraph.com/explained/what-is-tether-usdt-and-how-does-it-work
- "Tether claims that every token is backed by a dollar held in its reserves"; "whenever a user deposits a US dollar to Tether's
  account" it "mints one Tether in return"; critics have questioned the backing — https://decrypt.co/resources/what-is-tether-usdt-stablecoin
- Direct customers are big: minimum $100,000 per redemption, $150 verification fee — https://cryptoslate.com/you-can-redeem-tether-usdt-11-on-tether-to-but-theres-a-catch/ (2022)
  (Not used in the voice; context for "customers' requests".)

Script claims → sources:
- "a black hole sent a crypto company a billion dollars. Then twice more, in under an hour." → TRONSCAN rows 1–3 (1B USDT ≈ $1B; USDT is pegged 1:1).
- "The black hole is real: an address on Tron where brand-new coins appear." → TRONSCAN label "Black Hole Address(0)"; mints come from it.
- "USDT ... from a company called Tether. Tether says each one is backed by a real dollar." → Cointelegraph explainer, Decrypt ("Tether claims").
- "It lands in a wallet called the Tether Treasury." → TRONSCAN label on TKHuVq…, txs in col. 6.
- "Tether's boss has called mints like this 'authorized but not issued'" → Ardoino quote (Dec 2023, Sept 2023 "replenish on Tron"). Said as his description of such mints, not a claim about these three specifically.
- "Stock on a shelf, for customers' next requests." → "inventory for next period issuance requests".
- "This was real: three one-billion mints on Tron, on August the twenty-first." → TRONSCAN.
- "A mint is stock on a shelf. It's only money once someone pays for it." → "authorized but not issued" + issued "when equivalent fiat reserves are deposited".
No price talk, no claim about what the mints do to prices.

## Fiction (caption says so)
The observatory, the alarm, the telescope, Stonks's post and his T-shirts are made up. The numbers are real.

## Genre and joke engine (candidates)
1. **sci-fi** (chosen): a first-contact film. Night sky, a radio-telescope observatory, a glowing black hole: a billion dollars
   arrives from the void. The on-chain address really is labelled "Black Hole", so the genre comes from a true detail. No skit has
   been sci-fi before; the last two were bedtime-story and lottery-win.
2. warehouse/workplace drama — the reveal is "inventory", but office has been done three times.
3. heist — money appearing in a vault; done three times, and nothing is stolen here.
Bit: **anticlimax** — humanity's first message from the void turns out to be a stock check. Last two skits: nursery-rhyme,
argues-back (anticlimax last used 30 Nov, five+ skits ago).
Stonks: has already told the internet ("money printer") and ends up selling T-shirts about it: new for him (rule d).

## Used (last five skits: this-little-piggy, the-bribe, the-convoy, double-it, the-screenshot) — none reused
Set-ups: bedtime story in bed ("this little piggy"), lottery win / bribing the narrator, mission briefing with trucks and decoys,
game show with a host, spy villain asking for photo access. Catchphrases/lines: "Piggies!", "Oink", "Language", "Yacht's booked",
"Shh. Ten billion", "Delete that", "Deal", "Synchronise watches", "Sent it", "Fee?", "Fucking abort", "And Mum's",
"Generosity/Exclusivity", "Screenshot", "Photos, please?", "Thank you", "Organised". Physical gags: Stonks in bed, the narrator
taking half a bitcoin, decoy for the decoy at a petrol station, frozen money, screenshot emailed to yourself. Endings: "You can buy the
shares. You can't buy the rules."; "Update your wallet app today."; "Check the fee before you send."; "Never send money to get
money."; "Delete every photo of them." No GET OUT (bedtime/convoy/bribe didn't either; this ends warmly-silly, a how-it-works skit:
no GET OUT).

## Joke pass (rule f) — the funniest ten seconds, three ways
- anticlimax: "Humanity's first message from the void... is a stock check." (kept)
- the-list: "You've prepared for war, for a peace treaty, and for a parking ticket." (weaker: generic)
- role-swap: the suit guy is the calm one, Stonks the alarmist ("Money printer!") (kept as Stonks's line, not the engine)
Send-to-a-friend moment: Stonks has already posted "money printer on" before anyone checked — the friend who forwards every
whale alert. "This is you."

## Script review
Round 1 REWRITE (clarity: hook said 'dollars' vs ending 'only money once paid'; Tron unexplained; ambiguous 'It'; 'This was real' echoed the-bribe; 'Takes requests?' unclear). Round 2 REWRITE with four line fixes and 'this passes once changed' (They're→The coins are; Do they deliver?→Is it for me?; trace the money to Tether's own wallet; name the T-shirts). All applied; 'Called it.' became 'Rude.' so Stonks's line follows the new set-up.
