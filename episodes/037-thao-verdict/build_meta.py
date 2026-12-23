import json, os
P = [c for f in ("a","b","c","d") for c in json.load(open(f"footage_pool_{f}.json"))]
skip = set(json.load(open("skip.json"))) if os.path.exists("skip.json") else set()
used = {}
for c in P:
    if c["name"] in skip: continue
    used.setdefault(c["src"], c)
gov = [
 ["U.S. Attorney's Office, N.D. Cal., Dec. 22, 2026: Former Oakland Mayor Sheng Thao, Thao's Longtime Partner, and Two Local Businessmen Convicted of Bribery and Fraud Offenses", "https://www.justice.gov/usao-ndca/pr/former-oakland-mayor-sheng-thao-thaos-longtime-partner-and-two-local-businessmen-0"],
 ["U.S. Attorney's Office, N.D. Cal., Jan. 17, 2025: Former Oakland Mayor Sheng Thao, Thao's Longtime Partner, and Two Local Businessmen Charged With Bribery Offenses", "https://www.justice.gov/usao-ndca/pr/former-oakland-mayor-sheng-thao-thaos-longtime-partner-and-two-local-businessmen"],
 ["Indictment, United States v. Thao et al., N.D. Cal. (filed Jan. 9, 2025)", "https://www.justice.gov/usao-ndca/media/1385311/dl?inline"],
 ["KTVU, Dec. 22, 2026", "https://www.ktvu.com/news/jury-reaches-verdict-corruption-trial-ex-oakland-mayor-sheng-thao"],
 ["CBS News San Francisco, Dec. 22, 2026", "https://cbsnews.com/sanfrancisco/news/sheng-thao-verdict-oakland-mayor-corruption-trial"],
 ["Courthouse News, Dec. 22, 2026", "https://www.courthousenews.com/jury-convicts-former-oakland-mayor-and-others-in-bribery-scheme/"],
 ["ABC7 News Bay Area, Dec. 23, 2026", "https://abc7news.com/post/jury-reaches-verdict-ex-oakland-mayor-sheng-thao-bribery-corruption-trial/20162341/"],
]
M = {
 "channel": "sworn",
 "title": "Sheng Thao: Oakland's Ex-Mayor CONVICTED, $95K Paid to Her Partner",
 "title_alternatives": ["Sheng Thao CONVICTED: $95K, a $75K Mailer, and 6 Counts", "Ex-Oakland Mayor Sheng Thao CONVICTED: $95K, a Mailer, and 6 Counts"],
 "summary": "On Dec. 22, 2026, a federal jury in Oakland convicted former Oakland Mayor Sheng Thao on all six counts: conspiracy to commit bribery, bribery involving federal funds, conspiracy to commit honest services fraud, honest services mail fraud and two counts of honest services wire fraud. Her longtime partner Andre Jones and businessmen David and Andy Duong were convicted too. The Justice Department says the evidence showed Thao promised official action as mayor in exchange for a $75,000 negative mailer campaign against her opponents and $95,000 in payments to Jones for a no-show job. Here is the case from the indictment, the Justice Department and the trial coverage, with real news footage.",
 "question": "A federal jury convicted Oakland's former mayor on all six counts. The statutory maximums on her counts add up to 95 years; the judge has not set a sentence. Was the verdict the right call? Tell us in the comments.",
 "hashtags": "#ShengThao #Oakland #courtcase #truecrime #documentary",
 "tags": ["Sheng Thao", "Sheng Thao guilty", "Sheng Thao verdict", "Oakland mayor convicted", "Sheng Thao trial", "David Duong", "Andy Duong", "Andre Jones", "Oakland corruption trial", "honest services fraud", "bribery trial verdict", "court case"],
 "sources": gov + [[f"Footage: {c['outlet']}, video {s} (posted {c['date']})", f"https://youtu.be/{s}"] for s, c in used.items()],
}
json.dump(M, open("meta.json", "w"), indent=1, ensure_ascii=False); print(len(used), "footage sources", len(M["title"]))
