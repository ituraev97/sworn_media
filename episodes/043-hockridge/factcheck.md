# Fact-check: 043 Hockridge, Short 1 and Short 2

Checked against: doj_2026-12-29_release.txt (D29), doj_2025-06-23_conviction.txt (D-jun), doj_2025-11-sentencing_hockridge.txt (D-nov), doj_2025-12-reis_sentencing.txt (D-reis), 5th Cir. opinion via FindLaw (5C), ABC15 Dec 30 2026 (ABC-out), ABC15 Jun 20 2025 (ABC-verdict).
Footage: the footage folder is not on disk, so clip content was not viewed. Labels are all "ARCHIVE · Source / date", which is acceptable if the clips are B-roll and do not appear to depict the specific event. Eyeball that no clip is captioned or cropped in a way that contradicts its line.

## Short 1 (short1.json)

| # | Item | Verdict | Notes / replacement |
|---|------|---------|---------------------|
| T1 | Title "Ex-TV Anchor Hockridge Loses Appeal: 10 Years, $65.6M #shorts" (61 chars) | FIX | DOJ says courts found losses "exceeding $65.6M" (D29), so "$65.6M" understates the finding and reads like her penalty. Her own Nov release says $63M, restitution is $63M+ to the SBA, and the headline figure is "$65 million". Replace: `Ex-TV Anchor Hockridge Loses Appeal: 10 Years in Prison #shorts` (63 chars) or `Ex-Anchor Hockridge Loses Appeal: 10 Years, $65M+ Fraud #shorts` (62 chars). |
| H1 | say/show: "A former TV news anchor just lost her appeal." | PASS | 5th Cir. affirmed Dec 24; DOJ release Dec 29. ABC15 anchor 2011-2018. |
| H1b | say/show: "Ten years in federal prison for a sixty-five million dollar pandemic loan fraud." | FIX | Stated as bare fact, and the figures conflict across DOJ releases. D-nov (her sentencing) says "over $63 million". D-reis and D29 headline say $65M. D29 says the district court found losses "exceeding $65.6M" for the conspiracy as a whole. $65M is a DOJ and court characterization of the whole conspiracy, not her personal take, and the single count she was convicted on is conspiracy. Replace say: "Ten years in federal prison, in a pandemic loan fraud the Justice Department puts at more than sixty-five million dollars." Replace show: "10 years in federal prison. DOJ puts the PPP fraud at over $65 million." |
| H1c | Tag "DOJ · DEC. 29, 2026" | PASS | D29 dated Tue Dec 29, 2026. |
| H1d | Number "10 YEARS" | PASS | 120 months, D-nov, D29. |
| H1e | Label "FIFTH CIRCUIT AFFIRMED · DEC. 24 · U.S. v. HOCKRIDGE, NO. 25-11332" | PASS | 5C: "Decided: December 24, 2026", "The judgment and sentence are AFFIRMED." |
| L2 | "Stephanie Hockridge co-founded Blueacorn in April twenty twenty, to help people get pandemic Paycheck Protection loans." | PASS | D-jun / D-nov: "co-founded Blueacorn in April 2020, purportedly to assist small businesses and individuals in obtaining PPP loans". The "purportedly" is dropped, but the following line sets up the fraud, and the wording is not unfavorable to her. Optional: "to help people apply for". |
| L3 | "The Justice Department says she and her co-conspirators fabricated payroll records, tax documents and bank statements." | PASS | D-jun: "Hockridge and her co-conspirators fabricated documents, including payroll records, tax documentation, and bank statements." It is correctly attributed to DOJ, and the jury verdict supports it. |
| L4 | "A jury convicted her in June twenty twenty-five. The sentence, ten years." | PASS | Verdict Fri Jun 20 2025 (D-jun, D-nov); sentenced Nov 21 2025 to 10 years. Do not copy the D29 phrase "In late 2025, Hockridge was convicted by a federal jury". That is a DOJ imprecision; sentencing was late 2025, the verdict was June. Script is correct. |
| L5 | "On December twenty-fourth, the Fifth Circuit unanimously affirmed. No reversible error." | PASS | D29: "on Dec. 24 ... unanimously affirmed ... 'no reversible error.'" 5C: "Finding no reversible error, we AFFIRM." Three-judge panel (Duncan, Engelhardt, Ramirez), no dissent noted. FindLaw does not state the vote, so "unanimously" rests on DOJ plus the absence of a dissent, which is acceptable. Nit: the quoted phrase in the on-screen text should be lowercase, “no reversible error.”, to match the quote. |
| L6 | "Yet ABC15 reports she is still out of prison, report date April twenty twenty-seven." | FIX | The facts are attributed correctly. ABC-out: reporting date "pushed back ... to April 2027"; she remains free; "remain out of prison more than a year after receiving her sentence." But "Yet" implies something improper, and the delay is a court-granted postponement. ABC15's article still says she is appealing (stale, since the appeal was decided Dec 24), so the script must not claim the reason. Replace say: "ABC15 reports she has not reported to prison. Her report date has been pushed to April twenty twenty-seven." Replace show: "ABC15 reports she remains out of prison; report date pushed to April 2027." |
| L7 | End: "Should she be reporting sooner?" (CTA "WHAT'S YOUR VERDICT?") | PASS | Opinion question. It is safer after the L6 fix, because L6 no longer implies wrongdoing. If kept as is, a viewer could read it as claiming the court erred. |

## Short 2 (short2.json)

| # | Item | Verdict | Notes / replacement |
|---|------|---------|---------------------|
| T2 | Title "Acquitted on 4 Counts, Sentenced to 10 Years: Hockridge #shorts" (63 chars) | PASS | True (4 wire fraud acquittals; conviction on conspiracy; 10 years). It is under 70 characters. Slight clickbait, because it omits that she was convicted. Optional safer version: `Hockridge: Cleared on 4 Counts, Convicted on 1, 10 Years #shorts`. |
| H1 | say/show: "Four counts, not guilty. One count, guilty. Ten years." | PASS | D-jun, ABC-verdict: acquitted of four counts of wire fraud, guilty of one count of conspiracy; D-nov: "guilty of one count". |
| H1b | Tag "U.S. v. HOCKRIDGE · N.D. TEX." | PASS | N.D. Tex. prosecution; 5th Cir. caption confirms. |
| H1c | Number "4 → 1 → 120"; label "NOT GUILTY · GUILTY · MONTHS IN PRISON" | PASS | 120 months = 10 years (D29). |
| L2 | "Stephanie Hockridge anchored the news at ABC15 in Phoenix, from twenty eleven to twenty eighteen." | PASS | ABC-verdict: ABC15 anchor 2011 to 2018. ABC15 is the Phoenix station. |
| L3 | "Then she co-founded Blueacorn, a pandemic loan company." | FIX | Blueacorn was a "lender service provider" that helped applicants complete PPP applications (D-jun, D29). It was not a lender, and "loan company" misdescribes it. Replace say/show: "Then she co-founded Blueacorn, a company that helped people apply for pandemic PPP loans." |
| L4 | "The jury cleared her of four wire fraud counts, but convicted her of conspiracy. The maximum was twenty years." | PASS | D-jun: "convicted of conspiracy to commit wire fraud and acquitted of four counts of wire fraud ... faces up to 20 years". ABC-verdict also says up to 20 years. Nit: "cleared" can imply exoneration. A legally precise alternative is "found her not guilty on four wire fraud counts". |
| L5 | "The judge gave her ten. Her husband, Nathan Reis, pleaded guilty and got ten too." | PASS | D-nov: 10 years. D-reis: Reis pleaded guilty Aug 2025 to conspiracy to commit wire fraud, 10 years. D29 headline and quote: "husband Nathan Reis", "Reis pleaded guilty ... 120-month sentence." |
| L6 | "Her appeal challenged venue, jury instructions and sentencing. The Fifth Circuit rejected them all." | PASS | D29: "unanimously rejected challenges to venue, jury instructions, evidentiary rulings, alleged Brady violations, sentencing, restitution, and loss calculations." 5C groups venue, deliberate-ignorance instruction, evidentiary rulings, Brady and sentencing. "Them all" is accurate. Optional: "Among more than a dozen challenges, the Fifth Circuit rejected them all." |
| L7 | End: "Four acquittals, ten years. Fair?" | PASS | Opinion question, with the facts stated correctly. Caution: the 5th Cir. addressed a sentencing issue about "acquitted conduct" (5C via FindLaw). If you imply the 10 years came from the acquitted counts, that is not supported by these sources. The script does not say so, so keep it that way. |

## Specific doubts

1. $65M vs $65.6M. DOJ's headline says "$65 million fraud". D29 body says the district court determined the conspiracy caused losses "exceeding $65.6M". Restitution is "exceeding $66 million, including more than $63 million owed to the SBA". Her own Nov 2025 release says $63M. Use "more than $65 million", attributed to DOJ or the court, not a flat "$65 million fraud". Avoid "$65.6M" alone, because it reads as exact and as hers.
2. "Unanimously affirmed" and "no reversible error": supported. DOJ states "unanimously"; the opinion says "Finding no reversible error, we AFFIRM." Date Dec 24, 2026 is confirmed.
3. June 2025 conviction: correct (verdict Fri Jun 20 2025). DOJ D29 "late 2025" is wrong or imprecise. Do not follow it. ABC-out says only "convicted in 2025".
4. Four acquittals, one conviction, 20-year max: all supported by D-jun and ABC-verdict. The conviction is one count of conspiracy to commit wire fraud.
5. Reis: pleaded guilty (Aug 2025), 10 years, 120 months. Supported. 5th Cir. affirmed his sentence Dec 18 (D29), which is not in the script.
6. ABC15: "remain out of prison" and "April 2027" are supported by ABC15 as the sole source. Attribute it ("ABC15 reports") and do not state the reason. Their article says she is appealing, which is now stale. Drop "Yet" (see L6).
7. Appeal issues: venue, jury instructions and sentencing were among more than a dozen challenges, and all were rejected. Supported.
8. Defamation and risk: everything rests on a jury verdict, a sentence and an affirmed appeal. Allegation vs finding is handled correctly in L3 ("The Justice Department says"). Risks fixed above: the $65M-as-her-personal-fraud framing, "Yet" insinuating improper treatment, and "loan company". Title lengths are 61 and 63 characters, both under 70.

## MUST-FIX
1. Short 1 hook (say and show): attribute and soften the $65 million figure. "Puts at more than $65 million", not a bare "$65 million pandemic loan fraud".
2. Short 1 title: drop "$65.6M". Use `Ex-TV Anchor Hockridge Loses Appeal: 10 Years in Prison #shorts`.
3. Short 1 line 6: remove "Yet". New say: "ABC15 reports she has not reported to prison. Her report date has been pushed to April twenty twenty-seven." Show: "ABC15 reports she remains out of prison; report date pushed to April 2027."
4. Short 2 line 3: replace "a pandemic loan company" with "a company that helped people apply for pandemic PPP loans". Blueacorn was a lender service provider, not a lender.

Nits, optional: lowercase "no reversible error" inside the quote marks; "found her not guilty" instead of "cleared her".

Counts: 21 items, 17 PASS, 4 FIX (T1, H1b, L6 in Short 1; L3 in Short 2).

## Applied (2026-12-31): all 4 FIX applied (title w/o $65.6M, hook wording DOJ-attributed, ABC15 line neutral, Blueacorn description) + 'not guilty' wording.
