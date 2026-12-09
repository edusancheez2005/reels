# The bribe — the 2010 value overflow bug (184 billion BTC), told as a lottery-win skit — sources (checked 9 Dec 2026, 04:00–04:30 UTC)

Morning run, Wed 9 Dec. No plan row; rota: crypto. Trend scout: nothing clears RUNBOOK §0b (insights/trends/2026-12-09.md).
Topic: backlog/skits.md "The bank error" (comedy), the next unmade skits line. The 1 Nov explainer (episodes/2026-11-01-184-billion-bug)
told this story straight 38 days ago; new angle: the richest night in history, from the inside, with "you" bribing the narrator.
topic_source = plan.

## Facts (every on-screen number and claim)
1. 15 Aug 2010, block 74,638: one transaction created 184,467,440,737.09551616 BTC. "Two addresses received 92.2 billion bitcoins
   each, and whoever solved the block got an extra 0.01 BTC". [Certain] — Bitcoin Wiki, "Value overflow incident":
   https://en.bitcoin.it/wiki/CVE-2010-5139 ; Decrypt (26 Aug 2020): "two addresses receiving just over 92 billion Bitcoin
   each—92,233,720,368, to be specific": https://decrypt.co/39750/184-billion-bitcoin-anonymous-creator
   - Script: "one hundred and eighty-four billion", "Ninety-two billion, in each of two wallets" (address = wallet, simplified).
2. The input was half a bitcoin: "the 0.5 BTC that was consumed by it" — it "appears to have come from a faucet and has not been
   used since". [Certain] — Bitcoin Wiki. So after the bad block was dropped, the 0.5 BTC was never spent: "back to half a bitcoin".
3. 21 million: the most bitcoin that can ever exist (the fix also rejected any output above 21M BTC). [Certain] — Bitcoin Wiki;
   184,467,440,737 ÷ 21,000,000 = 8,784 → "nearly nine thousand times" (our arithmetic).
4. Cause: "the code used for checking transactions before including them in a block didn't account for the case of outputs so
   large that they overflowed when summed." [Certain] — Bitcoin Wiki. The first forum report: "It uses an integer overflow to make
   a negative total transaction." — lfm, "overflow bug SERIOUS", 15 Aug 2010: https://bitcointalk.org/index.php?topic=823
   → "the total rolled over ... came out below zero. Check passed." The mileage counter is our analogy, not a quote.
5. Who spotted it: Jeff Garzik (jgarzik), thread "Strange block 74638", 15 Aug 2010, 06:08:49 PM forum time (UTC, by the thread's
   own CDT conversion): "The "value out" in this block #74638 is quite strange:" [Certain] — https://bitcointalk.org/index.php?topic=822 ;
   Decrypt: "spotted on the Bitcoin Talk forum by Jeff Garzik". Block timestamp 1281891957 = 15 Aug 2010 17:05:57 UTC (from the
   block dump in that thread) → his post ~1 h later, "That evening" (UK/UTC). Who he is: early Bitcoin developer (Bloq team page,
   checked 1 Nov: "spent five years as a Bitcoin core developer"). Quoted exactly in the voice and shown as the real forum page.
6. The fix: "A new version of the client was published within five hours of the discovery that contained a soft forking change
   ... that rejected output value overflow transactions." [Certain] — Bitcoin Wiki; Decrypt: "It took just five hours before a
   "soft fork" was rolled out" ... "Bitcoin patch 0.3.10, was implemented by Bitcoin's pseudonymous creator, Satoshi Nakamoto".
   Satoshi in topic 823: "Patch is uploaded to SVN rev 132!", upgrade steps "1) Shut down ... 3) Upgrade." → "Within five hours,
   a fix. Updated computers throw your block out." and the step "The fix was an update."
7. "the "good" block chain overtook it at a block height of 74691" (dated 16 Aug 2010) [Certain] — Bitcoin Wiki; block 74691
   timestamp 2010-08-16 08:20:08 UTC (mempool.space, checked 1 Nov 2026 in the 184-billion-bug research) → "By morning".
   theymos in topic 823: "Only this aberrant transaction and coins generated after it in the block chain will be removed."
8. Who made the transaction: unknown — Decrypt: "To this day, the person behind the exploit remains unknown". So "you" is
   fiction, and the caption says so.

## Not used
- Price in Aug 2010 (Decrypt gives ~$0.07 for the day of the patch): no price talk needed.
- Exact hours the bad chain lived (~15 h, 17:05 → 08:20 UTC): "by morning" is enough.

## Genre candidates
- **lottery-win** (chosen): the night you become the richest person who ever lived, and the morning after. Neither of the last two
  skits (the-convoy: mission-briefing; please-hold: call-centre) and no earlier skit used it.
- rags-to-riches biopic in five hours: grand title cards; but too close to the-stakeout's fast-forward title cards.
- courtroom (the People v. a block): the-trial (30 Nov) was courtroom.

## Joke engine: argues-back (bribe the narrator)
The suit guy can hear the narrator and keeps trying to bribe him to stop explaining, with money that can't exist ("Ten billion",
"Twenty billion"), then, back to his real balance, "Half a bitcoin?" — and the narrator takes it: "Deal." Not used by either of the
last two skits (overkill, phone-menu) or any earlier one.
Joke pass, the best ten seconds three ways: (1) argues-back bribe escalation (kept); (2) the-list of what you buy in one night
(yacht, an island, the island next to it) — first-thing-anyone-would-write, cut; (3) deadpan-sums "nine thousand times everything
that can ever exist" — kept as one line inside (1).
The send-to-a-friend moment: "[suit] Twenty billion." straight after "No." — bribing the narrator with money that doesn't exist;
and the anticlimax payoff, "Half a bitcoin?" / "Deal." ("this is you negotiating").
Stonks: barely in it — one line, "Is one mine?" (the second wallet), then he is at the yacht. No clapping, no jumping.

## Used (last five skits; nothing reused)
- the-convoy: overkill trucks/decoys, "Synchronise watches", intern "Sent it", "Fucking abort", fee-for-space, Swindon petrol; ends on step + pause.
- please-hold: phone menu, "press one", "Your money is important to us", sandwich/"Any mustard?", "Please hold." ending.
- double-it: game show host, "And Mum's.", robot questions, "Generosity./Exclusivity.", "No refunds."
- the-screenshot: SparkCat villain "Photos, please?", "Lunch. Lunch. Sunset.", "Organised."
- mr-five-percent: "Every hero has...", lanyard, "Autograph?", "Nice handwriting.", "Not accounting!", "Still my hero."
This script: no clapping, no mum, no GET OUT (none in the last five either, but the ending here is a deal, not a disaster), no swear.

## Step for today
"The fix was an update. Update your wallet app today." — the bug was fixed by a new client version that people had to install
(fact 6); same lesson for any wallet software today. Caption line 2.
- Also off-limits: the 1 Nov explainer's wording (episodes/2026-11-01-184-billion-bug): "never sends more than it takes in",
  "rolled over, like a car's mileage counter", "Updated computers threw the bad block away". The mileage counter was cut.

## Script review
- Round 1 (fresh agent): REWRITE (light) — 144 words; "Ten billion if you stop talking" too long for a character; hook had no
  unit; opening shape echoed the-convoy ("someone moved... / you'd like to"); Stonks's line was another one-word question;
  explanation echoed the 1 Nov explainer; "below zero" → "check passed" had no link; "block" unexplained. Jokes scored: Twenty
  billion 4, Garzik's "quite strange" 4, Half a bitcoin?/Deal 4. Applied its lines (Yacht's booked; Shh. Ten billion; minus
  number; "Minus is less than half a bitcoin"; "erase your payment"); hook keeps a real event and puts "you" second.
- Round 2: PASS (cut two words to 140; applied).
