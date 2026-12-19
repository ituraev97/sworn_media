import json, datetime
P = [c for f in ("a","b","c","d") for c in json.load(open(f"footage_pool_{f}.json"))]
skip = set(json.load(open("skip.json"))) if __import__("os").path.exists("skip.json") else set()
used = {}
for c in P:
    if c["name"] in skip: continue
    used.setdefault(c["src"], c)
gov = [
 ["Press release 26-109, U.S. Attorney's Office S.D.N.Y., Apr. 23, 2026: U.S. Soldier Charged With Using Classified Information To Profit From Prediction Market Bets", "https://www.justice.gov/usao-sdny/pr/us-soldier-charged-using-classified-information-profit-prediction-market-bets"],
 ["Indictment, United States v. Van Dyke (S.D.N.Y.), attached to the release", "https://www.justice.gov/usao-sdny/media/1437781/dl"],
 ["Press release 26-387, U.S. Attorney's Office S.D.N.Y., Dec. 18, 2026: Statement of Deputy U.S. Attorney Sean S. Buckley on the conviction", "https://www.justice.gov/usao-sdny/pr/statement-deputy-us-attorney-sean-s-buckley-conviction-gannon-ken-van-dyke"],
 ["CBS News, Dec. 18, 2026", "https://www.cbsnews.com/news/gannon-ken-van-dyke-maduro-polymarket-wire-fraud/"],
 ["Courthouse News, Dec. 18, 2026", "https://www.courthousenews.com/jury-clears-special-forces-soldier-of-prediction-market-insider-trading"],
 ["iGaming Business", "https://igamingbusiness.com/prediction-markets/mixed-verdict-for-us-soldier-in-polymarket-maduro-case"],
 ["Law Commentary", "https://www.lawcommentary.com/articles/polymarket-soldier-wire-fraud-insider-trading-maduro-verdict"],
 ["Skadden alert, Apr. 24, 2026", "https://www.skadden.com/insights/publications/2026/04/sdny-cftc-announce-parallel-enforcement-actions"],
]
M = {
 "channel": "sworn",
 "title": "Gannon Van Dyke: $400K Maduro Raid Bets, CONVICTED on 1 of 5",
 "title_alternatives": ["Soldier Who Bet on the Maduro Raid: Guilty of Wire Fraud, Cleared on 4", "Van Dyke's Polymarket Bets on Maduro: Feds Say $409,881 Profit"],
 "summary": "On Dec 18, 2026 a federal jury in Manhattan convicted Army Special Forces Master Sergeant Gannon Ken Van Dyke of one count of wire fraud over Polymarket bets on the Maduro raid, and acquitted him on four other counts (U.S. v. Van Dyke, S.D.N.Y., Judge Margaret Garnett). Prosecutors say about $33,000 in bets, placed before Operation Absolute Resolve, earned him $409,881. The jury cleared him of using and stealing government information, commodities fraud and the monetary-transaction count. Here is the case from the indictment, the Justice Department releases and the reporting, with real news footage.",
 "question": "A soldier prosecutors say helped plan the raid bet on it. The jury convicted him on one count and cleared him on four. Was that the right verdict? Tell us in the comments.",
 "hashtags": "#GannonVanDyke #Polymarket #Maduro #courtcase #documentary",
 "tags": ["Gannon Van Dyke", "Van Dyke Polymarket", "Polymarket Maduro bet", "Polymarket insider trading", "soldier convicted wire fraud", "Maduro raid bets", "prediction market insider trading", "Operation Absolute Resolve", "Special Forces soldier verdict", "SDNY wire fraud", "Polymarket soldier", "court case"],
 "sources": gov + [[f"Footage: {c['outlet']}, video {s} (posted {c['date']})", f"https://youtu.be/{s}"] for s, c in used.items()],
}
json.dump(M, open("meta.json", "w"), indent=1, ensure_ascii=False); print(len(used), "footage sources")
