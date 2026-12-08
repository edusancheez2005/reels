# Please hold: Charles Ponzi and the postal coupons, Boston, 1920

Topic source: backlog/markets.md. No plan row for Tue 8 Dec evening. First unchecked line: "The stamp" (origin). Last two posted skits: mission-briefing (the-convoy, this morning), game-show (double-it), so the line qualifies.
Not covered before (grep: Ponzi appears only as a passing word in the 7 Nov Quadriga research). Not today's morning subject (a bitcoin transfer fee); the midday scout made nothing. A 106-year-old case: no market event of today, no current politician. It is a fraud in which investors lost money; nobody was physically hurt, and the skit's "you" is a customer, not a mocked victim.
Real people: Ponzi is named once, with his plea, from the Postal Museum / Postal Inspection Service record. "You", Stonks, the phone menu and every line they say are invented (there were no phone menus in 1920; the caption says the call is made up). No line is put in a real person's mouth.
Live check: Windsor reads are still paused (free plan, 2 accounts connected), so the duplicate check was done against the repo after git pull, as on 4–8 Dec.

## Sources (all found by web search in this run, then opened with the fetch tool)
- [PM] Smithsonian National Postal Museum, "Ponzi Scheme" (Behind the Badge: the U.S. Postal Inspection Service): https://postalmuseum.si.edu/exhibition/behind-the-badge-case-histories-scams-and-schemes/ponzi-scheme
- [SM] Smithsonian Magazine, Mary Darby, "In Ponzi We Trust": https://www.smithsonianmag.com/history/in-ponzi-we-trust-64016168/
- [NARA] US National Archives, Prologue, Summer 2010, "When Ponzi's Bubble Burst": https://www.archives.gov/publications/prologue/2010/summer/ponzi-inmate-case-file
- [MM] Mass Moments (Mass Humanities), "July 24, 1920: Ponzi Scheme Begins to Unravel": https://www.massmoments.org/moment-details/ponzi-scheme-begins-to-unravel.html
- [USPIS] US Postal Inspection Service, "Organized Crime and Illegal Schemes": https://www.uspis.gov/about/history-of-uspis/organized-crime-and-illegal-schemes
- [SIDE] Smithsonian "Sidedoor" podcast transcript, season 4 episode 16, "Ponzi's Scheme": https://www.si.edu/sites/default/files/s4-e16_ponzis_scheme_.pdf

## Facts
1. The idea (voiced: "We buy postal coupons where money is cheap, and swap them in America for pricier stamps"): an international reply coupon "could be purchased in one country and then redeemed in another" for that country's stamps [PM]; Ponzi planned to buy them "in bulk from countries with depressed currencies, like Italy and Romania" and turn them into US stamps at a discount [MM]; same in [NARA], [USPIS]. A coupon bought in Spain for 30 centavos could be "exchanged for a U.S. postage stamp worth 5 cents" [SM].
2. The promise, 50% in 45 days: "promising them a 50% profit in 45 days" [PM]; "a 50 percent return within 45 days" [MM]; his May 1920 flyer: "fifty percent profit on your investment, payable forty-five days from date of investment" [MM]. (First 90 days, later 45 [SM].)
3. How many people, 30,000: "In seven months, 30,000 people invested more than $10,000,000" [MM]. [SM] says "some 40,000 people joined"; [SIDE] "about 15,000 investors" by July 1920. Sources disagree, so the voice uses [MM]'s 30,000, the middle figure and the one on the receipt.
4. How much, about $15 million: "roughly $15 million" over eight months [NARA]; "an estimated $15 million in eight months" [SM]; "more than $15 million" [USPIS]. [MM]'s "more than $10,000,000" is the seven-month figure and does not contradict it. Voiced as "about fifteen million".
5. Boston; the Securities Exchange Company, School Street; opened December 1919 [MM, SM, USPIS].
6. How it really worked ("It is currently paying caller number one"): "using funds from new investors to pay off the old" [PM]; "forced to pay off the early investors with the funds received from newer investors" [USPIS]; "only by using the money coming in from later investors" [NARA]; "pay off early investors with funds raised from later ones" [MM].
7. The coupons weren't there ("Option three is unavailable"): Postal inspectors found worldwide coupon sales "were not nearly high enough to support Ponzi's story" [PM]; "there were not enough reply coupons on earth to meet the demand" [MM]; the Boston Post's 30 July 1920 headline: "New York Postmaster Says Not Enough in Whole World to Make Fortune Ponzi Claims" [SIDE].
8. The $61: a final audit "turned up $61 worth of the coupons, according to Dunn" [SM] (Donald Dunn, Ponzi's biographer). One source, so it is voiced with the attribution: "His biographer says the audit found sixty-one dollars of coupons." [SIDE] goes further ("no evidence that Ponzi bought a single International Reply Coupon"); not voiced.
9. The sandwiches ("He really handed them out"): when the Boston Post story started a run in late July 1920, "thousands stormed School Street to redeem their investment vouchers" and Ponzi had "sandwiches and coffee" handed to the people in line [SM]; "people stood in lines down the block, waiting hours" [SIDE].
10. The plea: charged "with using the mails in a scheme to defraud"; pled guilty in November 1920 and was "sentenced to five years" [PM]; "On November 1, 1920, he pled guilty to 86 counts of mail fraud and was sentenced to five years in federal prison" [USPIS] ([MM] says two counts: the count is not voiced). Voiced: "pleaded guilty to mail fraud".
11. Not voiced: investors "received less than 30 cents on the dollar" [SM]; "Half-a-dozen banks crashed" [SM]; deported to Italy 7 Oct 1934 [PM, SM]; died in Rio de Janeiro 18 Jan 1949 [SM]; an earlier term in Canada for forgery [SM, NARA].

Not used: "160 million coupons needed, 27,000 in circulation" (widely repeated; not on any page opened in this run, so cut). The profit per coupon (sources differ: [SM] says about 10 percent in theory).

On screen: $15 MILLION (4), CALLER 30,000 (3), 50% IN 45 DAYS (2), $61 (8), the name on the receipt, the last line as the held tag. Receipt: the Mass Moments page's own paragraph, captured live at phone width (facts 2, 3, 6). The Postal Museum page served a "verify you are human" check to the capture, so it is a source but not the receipt.

## Genre and joke engine
Candidates: (a) a customer-service call: the whole swindle arrives as an automated phone menu ("press three to see the coupons"); (b) an infomercial with "But wait, there's more" as the mechanism (cut: a TV host and a studio two days after double-it's game show); (c) a press conference where every fact gets a corporate euphemism (cut: one-word reframes are double-it's "Generosity." / "Exclusivity.").
Picked (a). Genre `call-centre` (never used). Bit `phone-menu`: the truth is delivered as hold messages, in the politest voice there is. Last two bits: overkill, red-flags-as-perks.
Shape (rule g): not the pilot's order. The true fact first, then the entire story as one phone call: the options are the plot, the unavailable option is the turn, the hold message is the explanation, the legal notice is the ending.

## Used (last five skits; none of it comes back)
- the-convoy: "Synchronise watches."; trucks and a decoy for the decoy; "Sent it." from his phone during the slideshow; "Abort. Fucking abort."; petrol in Swindon.
- double-it: "Welcome to Double It"; a TV host; three questions answered "Generosity." / "Exclusivity." / "The host?"; "And Mum's."
- mr-five-percent: "Every hero has a..."; "No cape. A lanyard."; "Autograph?"; "Not accounting!"; "Still my hero."
- the-screenshot: "Lunch. Lunch. Sunset."; "Photos, please?" / "Thank you."; "Organised."
- sheriff-of-sterling: "Call." twice; "He hasn't looked at his cards."; "Bollocks."; "Sign's wrong."
Here: no swearing (the convoy's reviewer asked to rest it), no clapping, jumping or dancing, no "GET OUT!". Stonks, new: he is the caller beside you who presses one again while you are trying to get out, and whose only question about the collapse is whether the free sandwich comes with mustard.

## The moment to send to a friend
"Your money is important to us. It is currently paying caller number one." For the friend who is in something that "pays every month".

## Joke pass (the funniest ten seconds, three ways)
- phone-menu (kept): "To see the coupons, press three." / "Three." / (silence) / "Option three is unavailable. Your money is important to us. It is currently paying caller number one."
- infomercial: "[suit] But wait. There's more!" / "More customers." ... "[suit] But wait—" / "There wasn't." (good, but the frame repeats double-it)
- understatement: "The post office checks. A small shortfall: all of the coupons." (softer)

## Script review (RUNBOOK §2a)
Round 1: REWRITE (jokes passed: best 5/5, "Your money is important to us. It is currently paying caller number one."; nothing reused from the last five; stranger read: "He really handed them out" had no owner and "really" implied the rest was invented; nobody pressed two; "recorded for the trial" with no trial in the record; 146 words). Applied: "The call is invented. The offer and the sandwiches were real." before the name; "Press two for how it works:" and you press it; "recorded as evidence"; Stonks presses one again on hearing where the money goes; 139 words. Round 2: PASS (best joke 5/5; the send-to-a-friend moment is the hold message).
Voiced at 55.4 s (57 s with the tail).

## Pictures
School Street with the line to the door (pawns in flat caps stand for the crowd; the two characters are the only people with faces); the company's office with nobody in it: a gramophone as the voice on the line, money on every surface, an empty coupon cabinet; your hallway with a three-button console (one, two and three dots); a sea with coupons on one shore and a stamp on the other. The modern phone and the phone menu are the declared fiction.
