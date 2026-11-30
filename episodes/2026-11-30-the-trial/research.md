# The trial — research (Mon 30 Nov 2026, morning)

Channel: crypto. Format: skit. Genre: courtroom. Bit: literal. topic_source: backlog (no plan row for Mon 30 Nov: the weekly plan
for 30 Nov–6 Dec isn't written yet; rota Monday = crypto; first unchecked usable skit in backlog/skits.md: "The trial"; The typo and
The joke above it were already made on 26/27 Nov). Morning scout 03:55: nothing cleared the §0b bar (insights/trends/2026-11-30.md).
Checked 30 Nov 2026, 04:00–04:40 London. Every URL below came from a web search.

## Facts (every on-screen claim comes from here)

1. **The DAO: an investment fund run by code on Ethereum; more than 11,000 people put money in; raised about $150M.**
   - CoinDesk, "Understanding The DAO Attack" (25 Jun 2016): The DAO (built by Slock.it) "having raised over $150m from more than
     11,000 enthusiastic members." https://www.coindesk.com/learn/understanding-the-dao-attack
   - The Block, "The DAO hack at 10" (18 Jun 2026): raised "roughly 12 million ETH, about $150 million at the time, from more than
     11,000 investors." https://www.theblock.co/post/405248/ethereum-130-million-security-fund-the-dao-hack-10-years
2. **The hook number: about $60 million taken (17 June 2016).**
   - Fortune, "Blockchain-based Venture Capital Fund Hacked for $60 Million" (18 Jun 2016): "more than $60 million worth of Ether".
     https://fortune.com/2016/06/18/blockchain-vc-fund-hacked/
   - Other outlets used $50M (The Block's 2026 headline; ether fell from over $20 to under $13 during the attack, CoinDesk), so the
     dollar figure depends on the moment; we say "sixty million dollars" per Fortune's contemporaneous figure. The ETH amount is firm:
     ~3.6M ETH (fact 4).
   - Date: Ethereum Foundation, "CRITICAL UPDATE Re: DAO Vulnerability", posted by Vitalik Buterin on June 17, 2016.
     https://blog.ethereum.org/2016/06/17/critical-update-re-dao-vulnerability/ ; The Block dates the attack 17 June 2016
     (CoinDesk: drained "By Saturday, 18th June", i.e. it ran into the 18th). On screen: "17 JUN 2016".
3. **The letter: claims the code allowed it, so the ether is "rightfully" his.** Fortune (fact 2): "an open letter claiming to be
   from the attacker", posted to Pastebin: "I have carefully examined the code of The DAO and decided to participate after finding
   the feature where splitting is rewarded with additional ether. I have made use of this feature and have rightfully claimed
   3,641,694 ether". CoinDesk notes its signature "wasn't valid – it could be fake" → we say "supposedly from the attacker".
4. **How: the code paid out first and updated the balance after; he asked again before the balance was updated. About a third of
   the fund.**
   - Ethereum Foundation post (fact 2): "an attacker called the 'split' function, and then calls the split function recursively
     inside of the split".
   - raftale (lecture notes on The DAO, 13 Oct 2024): "In the SplitDAO code, the transfer occurs before the account balance is reset
     to zero." https://raftale.github.io/2024/10/13/eth-P23-TheDAO-English
   - CertiK, "What is a reentrancy attack?": "first checking the balance, then sending the funds, and then finally updating its
     balance" / "repeatedly call the withdraw function before the vulnerable smart contract has had time to update the balance";
     The DAO hacked "due to a recursive call bug", about 3.6M ether drained. https://www.certik.com/blog/what-is-a-reentracy-attack
   - The Block (fact 1): "roughly 3.6 million ETH, about a third of the fund."
5. **Frozen for 28 days.** CoinDesk (fact 1): "the ether in this newly created child DAO can't be accessed for 28 days, as that is
   the initial funding period." (EF post: "at least for another ~27 days" — counted from 17 June; the period itself is 28 days.)
6. **The fix: a hard fork; most of Ethereum changed the rules once and moved the money back for investors to claim (20 July 2016).**
   Ethereum Foundation, "Hard Fork Completed" (Vitalik Buterin, July 20, 2016): "Block 1920000 contained the execution of an
   irregular state change" that "transferred ~12 million ETH from the 'Dark DAO' and 'Whitehat DAO' contracts into the WithdrawDAO
   recovery contract"; "roughly 85% of miners mining on the fork". The Block (fact 1): on 20 July 2016, at block 1,920,000, "roughly 85% to 89% of voters" supported the fork ("Most of Ethereum voted"). https://blog.ethereum.org/2016/07/20/hard-fork-completed
   ("handed the money back" = moved into a recovery contract DAO token holders withdraw from.)
7. **The rest refused; that chain still runs as Ethereum Classic, where the attack stands.** The Block (fact 1): "a hard fork that
   split the chain into Ethereum and Ethereum Classic"; "On the original chain, Ethereum Classic, the hack stood as recorded and the
   attacker kept their share of ETC." "Code is law" = the position of those who refused: ethereumclassic.org "Code Is Law" page and its blog post "Code is Law"
   (9 Sep 2016) https://ethereumclassic.org/why-classic/code-is-law · https://ethereumclassic.org/blog/2016-09-09-code-is-law ;
   the ETC "Declaration of Independence" (13 Aug 2016) https://ethereumclassic.org/blog/2016-08-13-declaration-of-independence
8. Background, not voiced: the SEC's 2017 report found DAO tokens were securities; the attacker has never been charged. Nobody is
   named in this skit.

One number in this skit: sixty million dollars (plus "a third", "twenty-eight days", the date).

## Fiction (said in the caption)
"You" are suing the program; Stonks is the judge; the courtroom, the defendant laptop and the split floor are jokes. The attacker
is never shown and never named; the only words attributed to him are the letter's, hedged ("supposedly").

## Genres considered
- courtroom (chosen): "The People versus a piece of code" — the attacker's own defence ("the code allowed it") is a courtroom
  argument, and "Ethereum split in two" can be shown literally as the courtroom splitting. Not used in the last 14 skits.
- heist: the plan, the vault, the one flaw — used by silver-brothers yesterday (the gate fails it).
- disaster: the drain in real time — used 26 Nov (the-typo).

## Joke engine: `literal`
"The chain split in two" happens to the courtroom: the floor cracks down the middle and the judge's half drifts away. The last two
skits used false-alarm and one-more.

## Used (last five skits: the-trillionaire, ten-coins, the-burger-index, overboard, the-silver-brothers) — none comes back
- Set-ups: "You have a hundred trillion dollars"; "A stranger is about to send you"; "about to lose a game show"; "Your phone just
  fell into the sea"; "You and your brother are about to buy". Today: you're already in court, suing a program.
- Lines: "One, two... Fourteen!", "Anything smaller?", "Where was I?", "Unsubscribe.", "Received.", "Much better.", "Burger." x3,
  "For fuck's sake.", "My coins!", "It's ringing!", "And the key?", "Mine's my wallpaper.", "Buy silver.", "One more." x3, "Nearly
  done.", "That's the plan.", "That's what an inside man is for." None reused. Stonks today: a judge who rules before the trial
  starts, then leaves with the other half of the room (new). No clapping. No swearing (two of the last five swore; reviewers flagged
  the swear as a tic).
- Physical gags: counting zeros, buzzers, false-alarm hours, the vault growing, an empty chair under a lamp (silver-brothers) — so
  no empty chair: the absent attacker is a letter on the dock. Today: a laptop in the dock, a cash machine that pays twice, the
  courtroom floor splitting.
- Endings: "Count what they buy", "Send a small amount first", "price the same thing in both", "Find your twelve words today",
  "You can't own the rulebook." Today: "It happened on..." (not ten-coins' "This was real:"), then the step "ask who can fix it if it breaks" over a held picture of the split room. No GET OUT
  (the last beat is the step, this week's test of a held step frame).

## Joke pass
The funniest ten seconds, three ways: (1) literal — the courtroom splits, the judge drifts off on the far half shouting
"Adjourned!" (kept); (2) argues-back — the defendant laptop answers every question with "the code allowed it" (cut: one-note);
(3) understatement — "A minor procedural issue: the network split in two." (cut: weaker picture).
**The send-to-a-friend moment:** "Your judge went with them." / "[stonks] Adjourned!" — the friend who always picks the other side.
