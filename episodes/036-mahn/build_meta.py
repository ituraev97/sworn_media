import json
P = [c for f in ("a","b","c","d") for c in json.load(open(f"footage_pool_{f}.json"))]
skip = set(json.load(open("skip.json"))) if __import__("os").path.exists("skip.json") else set()
used = {}
for c in P:
    if c["name"] in skip: continue
    used.setdefault(c["src"], c)
gov = [
 ["U.S. Attorney's Office, D.N.H., Nov. 28, 2023: Derry Man Pleads Guilty to Passport Fraud and Hacking a Telecommunications Company", "https://www.justice.gov/usao-nh/pr/derry-man-pleads-guilty-passport-fraud-and-hacking-telecommunications-company"],
 ["U.S. Attorney's Office, D.N.H., May 3, 2023: Derry Man Indicted for Passport Fraud and Aggravated Identity Theft", "https://www.justice.gov/usao-nh/pr/derry-man-indicted-passport-fraud-and-aggravated-identity-theft"],
 ["Plea agreement, United States v. Mahn, 1:23-cr-00017-LM (D.N.H.), Doc. 21", "https://archive.org/download/gov.uscourts.nhd.60826/gov.uscourts.nhd.60826.21.0.pdf"],
 ["Indictment, United States v. Mahn (D.N.H.), Doc. 1", "https://archive.org/download/gov.uscourts.nhd.60826/gov.uscourts.nhd.60826.1.0.pdf"],
 ["Criminal complaint and FBI affidavit, United States v. Mahn, 1:21-cr-00177 (N.D. Ill.), Doc. 1", "https://archive.org/download/gov.uscourts.ilnd.397146/gov.uscourts.ilnd.397146.1.0.pdf"],
 ["Fox News, Dec. 17, 2026", "https://www.foxnews.com/us/judge-accidentally-freed-hacker-months-before-plane-vanished-now-hes-out-us"],
 ["Boston Globe, Dec. 18, 2026", "https://www.bostonglobe.com/2026/12/18/metro/who-is-andrew-mahn-missing-nh-pilot/"],
 ["AVweb, Dec. 17-18, 2026", "https://avweb.com/aviation-news/missing-plane-found-canada-pilot-russia/"],
 ["Newsweek, Dec. 17-18, 2026", "https://newsweek.com/us-fugitive-andrew-mahn-business-norway-escape-russia-12838874"],
 ["NHPR, Dec. 16, 2026", "https://www.nhpr.org/nh-news/2026-12-16/missing-plane-nh-newhampshire-missing-pilot-andrew-mahn"],
 ["Global News, Dec. 18, 2026", "https://globalnews.ca/news/12198280/missing-us-plane-found-quebec-airport-pilot"],
 ["WCVB, Dec. 20, 2026", "https://www.wcvb.com/article/mahn-moscow-russia-dougan-grand-jury-dec-20-2026/74753547"],
]
M = {
 "channel": "sworn",
 "title": "Andrew Mahn: Convicted Hacker, Rented Plane Found Empty, Moscow Claim",
 "title_alternatives": ["Andrew Mahn: 1 Year and a Day, Then a Rented Plane Went MISSING", "Missing NH Plane Found in Quebec: Convicted Hacker Says He's in Moscow"],
 "summary": "On Dec. 13, 2026 a rented Piper took off from Laconia, New Hampshire, and its transponder signal was last seen about 34 minutes later. Four days later it was found empty at an airport in Saint-Hyacinthe, Quebec. The man believed to have flown it, Andrew Mahn, is a convicted federal felon still on supervised release: he pleaded guilty in 2023 to wire fraud (a spear-phishing hack of his former employer) and passport fraud (a false-name application filed while free on release), and got 12 months and a day. A judge's own docket entry in March 2026 called her early release of his supervision \"a mistake.\" WIRED reports Mahn told it he is in Moscow; U.S. officials have not confirmed where he is. Here is the case from the court records, the Justice Department and the reporting, with real news footage.",
 "question": "A convicted hacker, still on supervised release, is believed to have flown a rented plane out of the country. Do you think he will ever stand in front of a judge again? Tell us in the comments.",
 "hashtags": "#AndrewMahn #courtcase #hacker #truecrime #documentary",
 "tags": ["Andrew Mahn", "Andrew Mahn plane", "Andrew Mahn Russia", "missing plane New Hampshire", "Laconia plane missing", "Saint-Hyacinthe plane found", "convicted hacker plane", "Mahn Motorola hack", "supervised release", "passport fraud", "John Mark Dougan", "court case"],
 "sources": gov + [[f"Footage: {c['outlet']}, video {s} (posted {c['date']})", f"https://youtu.be/{s}"] for s, c in used.items()],
}
json.dump(M, open("meta.json", "w"), indent=1, ensure_ascii=False); print(len(used), "footage sources", len(M["title"]))
