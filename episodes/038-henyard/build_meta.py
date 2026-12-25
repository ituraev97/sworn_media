import json, os
P = [c for f in ("a","b","c","d") for c in json.load(open(f"footage_pool_{f}.json"))]
skip = set(json.load(open("skip.json"))) if os.path.exists("skip.json") else set()
used = {}
for c in P:
    if c["name"] in skip: continue
    used.setdefault(c["src"], c)
gov = [
 ["U.S. Attorney's Office, N.D. Ill., Dec. 15, 2026: Former Mayor of Dolton, Ill. Indicted on Federal Charges for Allegedly Embezzling Government Funds for Personal Use", "https://www.justice.gov/usao-ndil/pr/former-mayor-dolton-ill-indicted-federal-charges-allegedly-embezzling-government-funds"],
 ["Indictment, United States v. Henyard and Woods, No. 1:26-cr-00641 (N.D. Ill., filed Dec. 10, 2026, unsealed Dec. 15), via the U.S. Attorney's Office release", "https://www.justice.gov/usao-ndil/media/1477731/dl?inline"],
 ["Indictment, United States v. Woods, No. 1:26-cr-00642 (N.D. Ill.)", "https://www.justice.gov/usao-ndil/media/1477736/dl?inline"],
 ["WTTW, Dec. 15, 2026", "https://news.wttw.com/2026/12/15/controversial-former-dolton-mayor-tiffany-henyard-hit-federal-conspiracy-charges"],
 ["ABC7 Chicago, Dec. 2026", "https://abc7chicago.com/post/former-dolton-mayor-tiffany-henyard-update-ex-thornton-township-supervisor-boyfriend-kamal-woods-indicted-fraud-charges/20166514/"],
 ["ABC7 Chicago: Lightfoot findings", "https://abc7chicago.com/post/former-chicago-mayor-lori-lightfoot-release-findings-investigation-dolton-mayor-tiffany-henyard/15158424/"],
 ["ABC7 Chicago: FBI at Dolton Village Hall", "https://abc7chicago.com/post/fbi-investigates-at-dolton-village-hall-subpoenas-issued/14696868/"],
 ["ABC7 Chicago: Fulton County primary", "https://abc7chicago.com/post/former-dolton-mayor-tiffany-henyard-wins-republican-primary-race-fulton-county-commission-georgia/19140952/"],
 ["CBS Chicago: 2021 Dolton mayoral race", "https://www.cbsnews.com/amp/chicago/news/tiffany-henyard-wins-race-for-mayor-of-dolton"],
]
M = {
 "channel": "sworn",
 "title": "Tiffany Henyard INDICTED: 'Glam Squad,' Vegas Shows, 11 Counts",
 "title_alternatives": ["Tiffany Henyard: Feds Say the 'Glam Squad' Was Paid by Taxpayers", "Tiffany Henyard INDICTED: $8,822 'Glam Squad' and 10 Theft Counts"],
 "summary": "On Dec. 15, 2026, federal prosecutors in Chicago unsealed an indictment charging former Dolton, Illinois mayor and Thornton Township supervisor Tiffany Henyard and her boyfriend Kamal Woods with conspiracy, and charging Henyard with ten counts of theft from programs receiving federal funds. The indictment alleges she used public money for a 'Glam Squad,' Las Vegas show tickets, trips, a vehicle stipend and a $10,000 foundation donation. An indictment is not evidence of guilt: Henyard and Woods are presumed innocent, and her lawyer says she looks forward to proving her innocence. Here is what the 34-page indictment says, line by line, with real news footage.",
 "question": "Tiffany Henyard and Kamal Woods are presumed innocent and the case is only beginning. Which allegation in the indictment surprised you most? Tell us in the comments.",
 "hashtags": "#TiffanyHenyard #Dolton #courtcase #truecrime #documentary",
 "tags": ["Tiffany Henyard", "Tiffany Henyard indicted", "Tiffany Henyard indictment", "Tiffany Henyard glam squad", "Dolton mayor", "Dolton Illinois", "Thornton Township", "Kamal Woods", "supermayor", "Henyard federal charges", "public corruption", "court case"],
 "sources": gov + [[f"Footage: {c['outlet']}, video {s} (posted {c['date']})", f"https://youtu.be/{s}"] for s, c in used.items()],
}
json.dump(M, open("meta.json", "w"), indent=1, ensure_ascii=False); print(len(used), "footage sources", len(M["title"]))
