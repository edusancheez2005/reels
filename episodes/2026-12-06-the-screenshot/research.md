# The screenshot — research (6 Dec 2026, morning, crypto)

Source of the topic: backlog/skits.md "The screenshot" (spy thriller), first unmade skits line. Trend scout passed (insights/trends/2026-12-06.md).

## Facts (all from Kaspersky's own pages, plus one independent outlet)
1. Kaspersky announced on 5 Feb 2025 a data-stealing Trojan it named SparkCat, "active in AppStore and Google Play since at least March 2024". "This is the first known instance of optical recognition-based malware appearing in AppStore."
   — https://kaspersky.com/about/press-releases/kaspersky-discovers-new-crypto-stealing-trojan-in-appstore-and-google-play (datePublished 2025-02-05)
2. "SparkCat uses machine learning to scan image galleries and steal screenshots containing cryptocurrency wallet recovery phrases." It reads the text in stored images with an OCR module (Google ML Kit); if it finds relevant keywords "it sends the image to the attackers". — same press release
3. "With this information, they can gain full control over a victim's wallet and steal funds." — same press release
4. "We identified 10 malicious apps in Google Play, and 11 in the App Store." "The total number of downloads from Google Play alone exceeded 242,000 at the time of analysis." All had been removed from the stores at publication. — https://www.kaspersky.com/blog/ios-android-ocr-stealer-sparkcat/52980/
5. "The first app where we detected SparkCat was a food delivery service called ComeCome, available in the UAE and Indonesia. The infected app was found on both Google Play and the App Store." It "requested access for a customer support chat right upon opening this chat, which looked completely natural." — Kaspersky blog (above)
6. All infected apps ask for gallery access; "as soon as the user grants access to specific photos or the entire gallery, the malware starts going through all the photos it can reach". Keywords include "Mnemonic"; the filter can also trigger on "certain word sequences in seed phrases". — Kaspersky blog (above)
7. Independent: The Hacker News, Feb 2025: the infected Google Play apps "are said to have been downloaded over 242,000 times"; campaign active since March 2024; apps removed from both stores as of 7 Feb 2025. — https://thehackernews.com/2025/02/sparkcat-malware-uses-ocr-to-extract.html
8. 2 Apr 2026: Kaspersky "identified a new variant of the SparkCat Trojan in the App Store and in Google Play — a year after the crypto-stealing malware was first discovered and removed from both platforms. The Trojan hides inside legitimate-looking apps and scans users' photo galleries for cryptocurrency wallet recovery phrases." Two infected apps on the App Store, one on Google Play; the iOS variant scans for English mnemonic phrases.
   — https://www.kaspersky.com/about/press-releases/kaspersky-discovers-new-sparkcat-variant-bypassing-app-store-and-google-play-security (datePublished 2026-04-02)
9. Kaspersky's advice: avoid "storing screenshots containing sensitive information in your gallery, including cryptocurrency wallet recovery phrases"; grant access only to specific photos when unsure. — press release (1) and blog (4)
10. Twelve words: a standard wallet recovery phrase (BIP-39) is commonly 12 (or 24) words; anyone with the phrase can restore the wallet. (Same standard used in episodes/2026-11-29-overboard/research.md.)

## Claims in the script → fact
- "A food delivery app is reading your photos, hunting for the twelve words that unlock your crypto." → 2, 5, 10 (the "you" is the skit's fiction; the food delivery app is the real ComeCome case).
- "Your crypto app said: write them on paper." → standard wallet practice; Kaspersky (9) says don't keep them in the gallery.
- "four thousand lunches", "missing noodles", the villain's manners, emailing the screenshot to yourself → fiction (jokes about "you"). Kaspersky's blog also warns you can "accidentally upload them to a messenger or file-sharing service".
- "The villain is called SparkCat." → 1 (the malware's real name; we don't claim why it's called that).
- "He never breaks in. He just asks." / "You tap Allow." → 6 (gallery permission, asked inside a support chat: 5).
- "He reads every picture." → 2, 6 (OCR: it reads the text in stored images).
- "He sends that photo to his bosses. Those words can empty your wallet." → 2 ("sends the image to the attackers"), 3.
- "In February twenty twenty-five, security firm Kaspersky reported SparkCat hiding in App Store and Google Play apps." → 1, 4 (announced 5 Feb 2025).
- "Over two hundred and forty thousand downloads on Google Play." → 4, 7 (242,000).
- "One app delivered food." → 5. (Fact 8, the April 2026 variant, was cut from the voice for length; it goes in the caption.)
- Step "Write the words on paper. Delete every photo of them." → 9.

## Format
Candidates: (a) spy thriller (the villain's lair, the mission, the agent who hides the secret in plain sight) — fits "a secret hidden among four thousand photos"; (b) heist (used 29 Nov); (c) nature-doc of a camera roll. Pick: **spy-thriller** (last two skits: western, noir).
Joke engine (bit): **polite-villain** — the master criminal never breaks in; he asks nicely, through a noodle support chat, and you say yes. Last two bits: literal, false-confession. Stonks is the villain (a Bond-ish lair, a cat, very good manners), not clapping.
Places: the villain's lair (doom red, wall of glowing photo tiles), your flat (blue evening, a giant phone standing like a wardrobe). Last three openers: studio/wall day, night, teal.

## Used in the last five skits (not reused)
sheriff-of-sterling: poker raise/call, "[stonks] Call.", "[suit] Bollocks.", "[stonks] Sign's wrong." ending. the-vanishing: detective office in rain, "[stonks] It's me / Also me / Different me", "Case still open. Still raining." forty-five-minutes: "[stonks] Mark all read.", "[suit] Put it back!", ending "[stonks] Ninety-eight." ten-guesses: "Please stop helping.", "Put. The fucking. Keyboard. Down.", "[stonks] Caps lock?". salad-oil: "[stonks] Bad knees.", "Sounds full", ending "[stonks] Says ninety percent." Recurring shape to avoid: ending on a Stonks callback one-liner (4 of 5) — this one ends on the suit guy's "Organised." (the screenshot emailed to himself) and the step. Also from ten-guesses: "Try password." / "No." and "write it on paper, lose the paper" — avoided. No clapping, no swear (two of the last five swore), no GET OUT (ending is the step on a held frame, the week's test).

## The moment someone sends to a friend
"You're asking support about missing noodles. You tap Allow." (both reviewers' pick). Ending gag: "You delete the screenshot. After emailing it to yourself." / "[suit] Organised."
(Round 1 review: the old "Backup." / "No." echoed ten-guesses' "Try password." / "No." — replaced; "Deep cover." cut; Kaspersky introduced as a security firm; "found" → "reported".)

## Joke pass (the funniest ten seconds, three engines)
- polite-villain (kept): "He never breaks in. He just asks." / "Photos, please?" / "You're asking support about missing noodles. You tap Allow."
- the-list: "SparkCat reads the text in every picture. Lunch. Lunch. Sunset. Twelve words." (kept as the scan beat)
- confident-wrong (dropped): the suit explaining that a screenshot is "basically a vault".

Round 2 review: the paper-then-photograph ending echoed ten-guesses ("write the password on paper... lose the paper") — replaced by the email gag; "Lovely" → "Thank you" (polite villain); "it" → "SparkCat"; "wallet" → "crypto app"; "home" → "his bosses"; "One" → "One app". Two rounds used; changes applied as the reviewer specified.
