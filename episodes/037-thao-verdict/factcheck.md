# Fact-check — episode 037 (Sheng Thao verdict)

Checked against: DOJ verdict release (doj_verdict.txt), DOJ indictment release (doj_indict.txt), the indictment (OCR plus page images and the card crops in img/ind_*.jpg), and pages I opened: KTVU (verdict, deliberations, closing-arguments articles and the Dec 1 closing video page), CBS San Francisco (verdict; opened twice), Courthouse News (verdict), ABC7 (verdict, deliberations, trial-start, timeline), NBC Bay Area (closings), KQED (prosecutors' closing). Oaklandside and KRON4 could not be fetched (robots/client error).

## Source-access caveats (read first)
- KTVU, CBS and Courthouse News were read through WebFetch summaries. This session's proxy blocks direct curl to ktvu.com and cbsnews.com.
- CBS: the two fetches disagreed on whether "evaluate our options", "very frustrated" and "no one is above the law" are in quotation marks. The second fetch said none of the three appears as a direct quote and the article paraphrases. I could not get a second outlet to confirm the wording. Treat all three as UNVERIFIED as verbatim quotes. FIX = paraphrase, no quote marks, no "quote" in SAY.
- Clip labels (outlet + "video posted" date): I cannot open the footage, so I did not verify the posting dates. Cosmetic: labels read "KPIX |" with a dangling pipe. Use the channel's full name or just "KPIX".
- Facts confirmed:
  - Trial opening statements were Oct 14, 2026 (jury selection ended Oct 13), per ABC7. "Mid-October" is OK.
  - Raid was June 20, 2024, on Thao's home and three other locations, per the ABC7 timeline.
  - Thao said "I have done nothing wrong" on June 24, 2024, per the ABC7 timeline.
  - Recall vote was Nov 5, 2024, per the ABC7 timeline.
  - Indictment unsealed Jan 17, 2025 (filed Jan 9), per DOJ.
  - Thao pleaded not guilty (ABC7 timeline). All four pleaded not guilty (Courthouse News).
  - Jury deliberations began Thursday Dec 3 (KTVU, ABC7).
  - Courthouse News says "12 days of deliberation". The calendar gap from Dec 3 to Dec 22 is 19 days, so "twelve days later" is wrong. Say "twelve days of deliberation" and attribute it to Courthouse News.
  - Tsai's closing was Dec 1 (Pacific time). KTVU's video "Ex-Oakland mayor's attorney says she committed no crimes" was posted Dec 1, 6:22 pm PST. NBC's Dec 1 article calls it the second day of closings, and KQED has the prosecution closing on Mon Nov 30. The script's "December second" is wrong (it is the UTC date).
  - Fine's rebuttal was Dec 3 (Courthouse News).
- 95-year arithmetic verified against DOJ: Thao's six counts are 18 USC 371 (5), 666(a)(1)(B) (10), 1349 (20), 1341 (20), and 1343 twice (20 + 20). Total = 95. This matches KTVU.
  - CBS's "up to 35 years" per defendant conflicts. Do not use it.
  - KTVU quotes Missakian differently ("No official is above the law, and no office is for sale"). The script uses the DOJ-release quote, which is verbatim from the release.
- Mario Juarez is a named cooperating witness, not a victim, and every outlet names him. OK to name. Do not link him to "Co-Conspirator 1" anywhere (the script does not).
- Privacy caution on the card for L31/L32: the Deal Points crop shows "TaylorFraud.com and StopIgnacio.com", which are names of real opposing candidates. They are public figures, but consider cropping those lines out.

---

## Script lines

**L00 OK.** Tuesday Dec 22, 2026, federal jury in Oakland and "former mayor" all match the DOJ release.

**L01 OK.**

**L02 FIX.** "A scheme that traded the power of the mayor's office" is FBI SAC Schelble's characterization, not DOJ's description of the trial evidence. "Attack mailer" and "$95,000 no-show job" are also compressions. The DOJ release says Thao promised official actions in exchange for a $75,000 negative mailer campaign and $95,000 in payments to Jones for a no-show job.
- SAY: The Justice Department says the evidence at trial showed that Thao promised official action as mayor in exchange for a seventy-five-thousand-dollar negative mailer campaign, and ninety-five thousand dollars in payments to her partner for a no-show job.
- SHOW: The Justice Department says the evidence at trial showed that Thao promised official action as mayor in exchange for a $75,000 negative mailer campaign, and $95,000 in payments to her partner for a no-show job.

**L03 OK.**

**L04 OK.**

**L05 OK.** DOJ says "two-month trial before Chief U.S. District Judge Yvonne Gonzalez Rogers". KTVU has deliberations starting Dec 3. Courthouse News has "12 days of deliberation". Optional: add "KTVU reported" to the Dec 3 clause.

**L06 OK.** KTVU: 7 women and 5 men; "had to be unanimously supported". Card matches DOJ (6 of 6).

**L07 OK.** Matches the DOJ release (1349 = conspiracy to commit honest services mail and wire fraud).

**L08 OK.** Matches DOJ descriptions of Jones, David Duong and Andy Duong.

**L09 OK.** KTVU: Jones and David Duong guilty on five counts each and acquitted of mail fraud. Andy Duong guilty on all seven. DOJ confirms only Thao and Andy Duong were convicted of mail fraud.

**L10 OK.** Verbatim against the DOJ release. "Quote ... End quote" is fine.

**L11 FIX.** The DOJ release gives 20 years for each count under 1349 (a conspiracy), 1341 and 1343. "Twenty years for each fraud count. Five years for the conspiracy" leaves it ambiguous whether the fraud conspiracy carries 20 or 5. The doc card matches the DOJ paragraph, so fix the speech.
- SAY: How much prison? The Justice Department lists the maximums. Twenty years for each fraud count, including the fraud conspiracy. Ten years for the bribery count. Five years for the bribery conspiracy. Add up the six counts against Thao and the ceiling is ninety-five years, KTVU reported.
- SHOW: How much prison? The Justice Department lists the maximums. 20 years for each fraud count, including the fraud conspiracy. 10 years for the bribery count. 5 years for the bribery conspiracy. Add up the six counts against Thao and the ceiling is 95 years, KTVU reported.

**L12 FIX.** Wording drift from the sources. DOJ: "after consideration of the U.S. Sentencing Guidelines". KTVU: "a sentencing date will likely be announced".
- SAY: That is a ceiling, not a prediction. The judge sets the sentence after considering the federal sentencing guidelines. No sentencing date has been announced. KTVU reported that a post-trial motion is expected in January, when a sentencing date will likely be announced.
- SHOW: same text with digits where needed (none).

**L13 FIX.**
- "Allowed to go home" is KTVU's reporting and is unattributed.
- "Evaluate our options" is UNVERIFIED as a verbatim quote (CBS paraphrases).
- "Disagreed with the verdict" is not what CBS says; CBS says disappointed.
- "Thao had no statement" is "at that time".
- SAY: KTVU reported the defendants were allowed to go home. Thao's attorney, Jeffrey Tsai, said the defense was disappointed and would evaluate its options, CBS reported. Thao had no statement at that time.
- SHOW: same.

**L14 OK.** The Abram quote is verbatim from the DOJ release. "Run by" ≈ "investigation by the FBI, USPIS, and IRS-CI". Optional: "conducted by".

**L15 OK.**

**L16 OK.** Paragraphs 3 and 24 of the indictment. Optional: "on or about January ninth".

**L17 OK.** Raid date, her home and other locations, and "done nothing wrong" (said June 24, 2024) are confirmed by the ABC7 timeline. Optional: "days later, she said".

**L18 OK.** Recall Nov 5, 2024 (ABC7). Unsealed Jan 17, 2025 (DOJ).

**L19 FIX (minor).** The release says "presumed innocent until proven guilty beyond a reasonable doubt". Do not truncate when reading the release's warning.
- SAY: ... All defendants are presumed innocent until proven guilty beyond a reasonable doubt.
- SHOW: same.

**L20 OK.** Thao pleaded not guilty (ABC7 timeline), and all four did (Courthouse News).

**L21 OK.**

**L22 FIX.** The card crop (img/ind_over.jpg) shows only the second half of paragraph 1. Paragraph 2 is not on screen, so the kicker "PARAGRAPHS 1 AND 2" and the narration "in two paragraphs" are not what is shown. Paragraph 2 also describes acts (spent $75,000, paid $95,000), not promises.
- SAY: The indictment opens with an overview of the arrangement. Thao, it says, promised to take official actions as mayor. To buy housing units from the Duongs' housing company. To extend the contract for their recycling company. And to appoint senior city officials they selected.
- SHOW: same.
- CARD title: "PARAGRAPH 1 · THE ARRANGEMENT". The src line is fine.

**L23 OK.** Paragraph 1: $75,000 for negative mailers targeting Thao's opponents and $300,000 for a no-show job to Jones.

**L24 FIX (card).** The speech is right (para 16: Oct 7; para 17: the messages, "Shortly after the meeting"). The card shows only paragraph 17 and no date, so the title "THE TEXT MESSAGES · OCT. 7, 2022" dates the messages, which the page does not.
- CARD title: "THE TEXT MESSAGES · AFTER THE OCT. 7, 2022 MEETING".
- Kicker "INDICTMENT · PARAGRAPH 17" is OK.
- "One month before the election" is 32 days, which is OK.
- Image quotes verified: "She will buy 100 units", "If mayor", "$30 million contract for 100 units".

**L25 OK.** Paragraphs 19 and 22 (Oct 11 fundraiser; Oct 17 check from the recycling company deposited into the businessman's account).

**L26 FIX.** There is no attribution on this line. The mailers on Nov 1 come from paragraph 23, and the winner date from paragraph 24.
- SAY: The indictment says the mailers went out to Oakland voters on November first. The election was held on November eighth. Thao was declared the winner on or about November twenty-first.
- SHOW: The indictment says the mailers went out to Oakland voters on November 1. The election was held on November 8. Thao was declared the winner on or about November 21.

**L27 OK.** Image of paragraph 25 verified: "So we may go to jail… But we are $100 million dollars richer." and "Money buys everything". Nov 18 is ten days after Nov 8. Kicker and title match the card.

**L28 OK.** Paragraphs 26 and 27.

**L29 OK.** Page image verified ("I gave the $20 k to Andre Jones as a loan– FYI."). Dec 14 is a week after Dec 7.

**L30 OK.** Paragraphs 54, 36 and 50.

**L31 FIX (card mismatch).** The speech is paragraph 30 (the dinner, $3M, 300 units). The card (img/ind_deal.jpg) shows only the paragraph 31 Deal Points list, which L32 narrates. Show a paragraph 30 crop, or move this card to L32.
- Either set the kicker to "INDICTMENT · PARAGRAPHS 30–31" with a two-paragraph crop, or keep "PARAGRAPH 31" and show it on L32.
- The SAY/SHOW text is verified against paragraph 30 and is OK.

**L32 OK.** Paragraphs 31 and 32 ("68,000 households x 3", "10 year extension", appointments, "Not missing" / "All right"). "Weeks later" is 17 days, which is OK.

**L33 OK.** Paragraphs 48 and 49 ("the deal is the deal"). Optional context line: the indictment adds that Duong said Thao was "not ready to purchase the housing units yet".

**L34 OK.**

**L35 FIX.** The indictment (para 42) says "During the March 9 meeting, THAO discussed appointing City Employee 1 ... Director", not after it. The preferred-by clause is "D. Duong, A. Duong, and Co-Conspirator 1".
- SAY: What did the mayor do in office? The indictment says she took steps. At the March ninth dinner, it says, Thao discussed making a person the Duongs and the businessman favored the director of the city's housing department.
- SHOW: ... At the March 9 dinner, it says, Thao discussed making a person the Duongs and the businessman favored the director of the city's housing department.

**L36 FIX.** The quote is not verbatim. Paragraph 44: "based on THAO's influence and direction, the Interim City Administrator appointed City Employee 1". SAY presents it as a quote and SHOW does not, so they also differ.
- SAY: The next day, March tenth, the indictment says, the interim city administrator appointed that person interim deputy director. The administrator did not think the person's experience qualified for a director-level job. But based on Thao's influence and direction, the indictment says, the administrator made the appointment.
- SHOW: The next day, March 10, the indictment says, the interim city administrator appointed that person interim deputy director. The administrator did not think the person's experience qualified for a director-level job. But based on Thao's influence and direction, the indictment says, the administrator made the appointment.

**L37 OK.** Paragraph 53.

**L38 FIX.** The line states the rent history as fact with no attribution, and the indictment says "Financial records indicate ... approximately December 2021".
- SAY: Then there is the rent. Financial records indicate, the indictment says, that from about December twenty twenty-one, Thao paid the rent on the home she shared with Jones. Later, they both contributed. Starting in January twenty twenty-three, soon after the payments to Jones began, Jones paid all of it.
- SHOW: Then there is the rent. Financial records indicate, the indictment says, that from about December 2021, Thao paid the rent on the home she shared with Jones. Later, they both contributed. Starting in January 2023, soon after the payments to Jones began, Jones paid all of it.
- Card (paragraphs 54–55) matches.

**L39 OK.** Paragraphs 46 and 47, and the attribution is at the line start. Optional "approximately late July".

**L40 OK.** Paragraph 63(l), May 14, 2024; June 20 is 5 weeks later.

**L41 OK.** Paragraph 15; the attribution is at the line start.

**L42 FIX.** The interview facts come before any attribution. The questions were about payments to Jones "from Housing Company or people associated with Housing Company".
- SAY: The last count was Andy Duong's alone. The indictment says that on June twentieth, twenty twenty-four, the day of the raids, agents interviewed him for about three hours. Three times, it says, they asked whether he knew of payments to Jones from the housing company or people tied to it. Each time, it says, he answered that he knew of none. The jury convicted him of making false statements.
- SHOW: The last count was Andy Duong's alone. The indictment says that on June 20, 2024, the day of the raids, agents interviewed him for about three hours. Three times, it says, they asked whether he knew of payments to Jones from the housing company or people tied to it. Each time, it says, he answered that he knew of none. The jury convicted him of making false statements.
- Card (paragraphs 56–57) matches.

**L43 OK.**

**L44 FIX (minor).** CBS says "Duong's former business partner" (singular). KTVU: main witness, pleaded guilty to a bribery conspiracy and agreed to cooperate. Courthouse News: one count of conspiracy to commit bribery.
- SAY: The trial opened in mid-October. Its central witness was Mario Juarez, a former business partner of David Duong, CBS reported. Juarez had already pleaded guilty to conspiracy to commit bribery, and agreed to cooperate.
- SHOW: same.

**L45 OK.** KTVU: Fine said jurors did not need to rely only on Juarez, and the evidence included text messages, secret audio recordings, photographs and electronic notes.

**L46 FIX.** There is a mid-quote omission: the KTVU quote is "No doubt Mario Juarez is a criminal. He pled guilty to engaging in a bribery conspiracy with these defendants, but Mario Juarez is not on trial here." The script splices two fragments with an invented "But".
- SAY: Fine told the jury, quote, no doubt Mario Juarez is a criminal. He pled guilty to engaging in a bribery conspiracy with these defendants, but Mario Juarez is not on trial here. End quote. KTVU reported.
- SHOW: Fine told the jury, "No doubt Mario Juarez is a criminal. He pled guilty to engaging in a bribery conspiracy with these defendants, but Mario Juarez is not on trial here." KTVU reported.

**L47 OK.** Courthouse News: Dec 3 rebuttal, "It doesn't make sense to bribe a public official without having the public official onboard." Verbatim.

**L48 FIX.** KTVU attributes the "liar / revenge" theory to "the defense", not specifically to Tsai telling jurors. "Pure fiction" is Tsai's phrase about Juarez's story (KTVU, opening statement).
- SAY: The defense went after Juarez. KTVU reported the defense said he was a liar who invented a corruption story to get revenge on enemies. Thao's lawyer, Jeffrey Tsai, called Juarez's story, quote, pure fiction.
- SHOW: same.

**L49 OK.** KTVU: at the start of trial, Tsai described Thao as a hard worker who survived homelessness and domestic violence and rose through Oakland politics to become mayor, leading the city through a series of crises. Optional: "at the start of the trial".

**L50 OK.** CBS: moved to dismiss before the case went to the jury; prosecutors said the lies were not material and the evidence was overwhelming. CBS paraphrases this. The line reports it as a paraphrase, so it is OK.

**L51 FIX.** Tsai's closing was Dec 1, not Dec 2. KTVU's video was posted Dec 1 at 6:22 pm PST, and NBC's Dec 1 article called it the second day of closings. The "no crimes" claim rests on KTVU's video headline only.
- SAY: In closing arguments, KTVU reported, Tsai told jurors Thao had committed no crimes. (If a date is kept: "on December first".)
- SHOW: In closing arguments, KTVU reported, Tsai told jurors Thao had committed no crimes. (If kept: "on December 1".)

**L52 FIX.** "Twelve days later" is wrong. The jury went out Dec 3 and returned Dec 22, which is 19 calendar days. 12 days is Courthouse News's count of deliberation days. "The director" is verbatim from ABC7 ("the director" of the alleged bribery scheme).
- SAY: Fine argued that David Duong was, quote, the director, of the scheme, ABC7 reported. Then the jury went out. Courthouse News counted twelve days of deliberation before the verdict.
- SHOW: Fine argued that David Duong was "the director" of the scheme, ABC7 reported. Then the jury went out. Courthouse News counted 12 days of deliberation before the verdict.

**L53 OK.**

**L54 FIX.** KTVU says "a post-trial motion" (singular) and attributes it. "Weighing its options" is OK as a paraphrase (CBS).
- SAY: Sentencing has not been scheduled. A post-trial motion is expected in January, KTVU reported. And Thao's lawyer says the defense is weighing its options, which in federal court can include an appeal.
- SHOW: same.

**L55 FIX.** "Very frustrated" is UNVERIFIED as a verbatim quote (CBS paraphrases).
- SAY: Attorneys for David Duong said they were very frustrated and believe it is a wrongful conviction, CBS reported.
- SHOW: same, no quote marks.

**L56 OK.** Verbatim from the DOJ release (Schelble: "a scheme in which public power was traded for private benefit"). The source is DOJ, not CBS, and the script does not claim CBS.

**L57 FIX.** UNVERIFIED as a verbatim quote (CBS paraphrases Lee).
- SAY: Oakland's current mayor, Barbara Lee, said no one is above the law, CBS reported.
- SHOW: same, no quote marks.

**L58 FIX.** Numbers match (6/6; $75,000; $95,000; 95 years). Only the single-outlet "12 days" needs attribution.
- SAY: So, the numbers. Six counts, six guilty verdicts. Seventy-five thousand dollars in mailers. Ninety-five thousand dollars in payments to Jones. Twelve days of deliberation, by Courthouse News's count. And a ceiling of ninety-five years that no one can yet say will matter.
- SHOW: So, the numbers. 6 counts, 6 guilty verdicts. $75,000 in mailers. $95,000 in payments to Jones. 12 days of deliberation, by Courthouse News's count. And a ceiling of 95 years that no one can yet say will matter.

**L59 FIX.** "Part of a pay-to-play scheme" and "a major American city" are narrator characterizations. "Pay-to-play" is FBI SAC Schelble's phrase, and "major" is an unsourced superlative. The jury convicted on bribery and fraud counts (DOJ title: "Convicted of Bribery and Fraud Offenses").
- SAY: A jury has convicted Oakland's former mayor of bribery and fraud offenses. What her sentence will be is not in the record yet. Was this verdict the right call? Tell us in the comments.
- SHOW: same.

---

## Shorts

**SHORT 1 — title: FIX.**
- "We Are $100 Million Richer" drops the word "dollars" from the quote, and implies Thao or the mayor said it. The speaker is the businessman (Co-Conspirator 1).
- Title: "$100 Million Dollars Richer": Text Quoted in Ex-Oakland Mayor's Indictment #shorts
- Hook line OK (para 25).

**SHORT 1 — line 1 SHOW: FIX.**
- Add the ellipsis from the original: “So we may go to jail... But we are $100 million dollars richer.” A text quoted in the indictment of Oakland's former mayor, Sheng Thao.
- SAY is OK. The rest of Short 1 is OK (Nov 18 = 10 days after Nov 8; "Money buys everything"; Dec 22; 6 and 7 counts).

**SHORT 2 — line 2: FIX.** SAY and SHOW differ, and SAY overstates ("a jury found she traded"). "Attack mailer" is not DOJ's term.
- SAY: The Justice Department says the evidence showed she promised official help in exchange for a seventy-five-thousand-dollar negative mailer campaign, and ninety-five thousand dollars in payments to her partner for a no-show job.
- SHOW: The Justice Department says the evidence showed she promised official help in exchange for a $75,000 negative mailer campaign, and $95,000 in payments to her partner for a no-show job.
- The title and hook are OK ("Guilty on 6 of 6 Counts"). Line 3 (95 years, KTVU) and line 1 are OK.

**SHORT 3 — line 2: FIX.** "Prosecutors said the deal was ..." is not attributed to a document, and it uses "attack mailer".
- SAY: The indictment describes the deal as official help from Oakland's mayor in exchange for payments to her partner and a negative mailer campaign.
- SHOW: same.
- Lines 1 and 3 are OK (para 49; raids June 2024; Dec 22; all four convicted). Optional context: the indictment adds that Duong said Thao was not ready to buy the units yet.

**SHORT 3 — title: FIX.** The title states the quote with no attribution.
- Title: "The Deal Is the Deal": Recorded Meeting Quoted in Oakland Indictment #shorts

---

## Titles and thumbnail words

**Title 1** "Sheng Thao: Ex-Oakland Mayor CONVICTED on 6 Counts, $95K No-Show Job" — **FIX (soften).** Convicted on 6 counts is true. "$95K No-Show Job" reads as if the job paid $95K and as a jury finding. DOJ says "$95,000 in payments to Jones for a no-show job". Safe version: "Sheng Thao: Ex-Oakland Mayor CONVICTED on 6 Counts, $95K in Payments to Partner".

**Title 2** "Sheng Thao GUILTY: A $95K No-Show Job and a $75K Attack Mailer" — **NOT SAFE as written.** It states both items as fact with no attribution, "attack mailer" is not the DOJ term ("negative mailer campaign"), and "$95K job" is misleading (see Title 1).

**Title 3** "Ex-Oakland Mayor Sheng Thao CONVICTED: $95K, a Mailer, and 6 Counts" — **SAFE.** It is only numbers and plain nouns, all in the DOJ release. It could be read as a total, but it is fine.

Safe titles: 3 as written; 1 with the fix above. Do not use 2.

**Thumbnail words**
- "GUILTY" — OK (jury verdict).
- "EX-MAYOR / 6 OF 6 COUNTS" — OK (DOJ, KTVU).
- "$95K NO-SHOW JOB / FOR HER PARTNER" — **FIX.** Same problem as Title 1. Use "$95K PAID TO HER PARTNER / 'NO-SHOW JOB' PER DOJ".
- "$75K ATTACK MAILER / IN HER CAMPAIGN" — **FIX.** "Attack" is not the DOJ term. "In her campaign" is misleading: the DOJ and the indictment say the Duongs' recycling company funded the mailers, which targeted Thao's opponents. Use "$75K NEGATIVE MAILERS / AGAINST HER OPPONENTS, PER DOJ".

---

32 fixes
- Script lines (23): L02, L11, L12, L13, L19, L22, L24, L26, L31, L35, L36, L38, L42, L44, L46, L48, L51, L52, L54, L55, L57, L58, L59.
- Shorts (5): S1 title, S1 line-1 SHOW, S2 line 2, S3 line 2, S3 title.
- Packaging (4): Title 1 soften, Title 2 not safe, thumbnail "$95K ..." line, thumbnail "$75K ..." line.
- Not counted: cosmetic "KPIX |" label; optional crop of the TaylorFraud/StopIgnacio lines.
