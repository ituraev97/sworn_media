import json, os
H = os.path.dirname(os.path.abspath(__file__)); os.chdir(H)
POOL = {c["name"]: c for c in json.load(open("pool.json"))}
FOOT = {"fXnxSPvDDHg": "KTVU FOX 2, Dec 23, 2026: https://youtu.be/fXnxSPvDDHg", "6ZZxKfaDmnI": "KTVU FOX 2, Jun 21, 2024: https://youtu.be/6ZZxKfaDmnI",
 "98GqdCuBP-E": "KPIX CBS News Bay Area, Dec 23, 2026: https://youtu.be/98GqdCuBP-E", "yZ7CXQXjRto": "KRON 4, Dec 23, 2026: https://youtu.be/yZ7CXQXjRto",
 "qNvG4KtLhI4": "ABC7 News Bay Area, Dec 23, 2026: https://youtu.be/qNvG4KtLhI4", "XviWVflBCmY": "KPIX CBS News Bay Area, Dec 23, 2026: https://youtu.be/XviWVflBCmY",
 "rR3a4hp43o8": "KPIX CBS News Bay Area, Dec 23, 2026: https://youtu.be/rR3a4hp43o8", "9LiAtZPvmnQ": "LiveNOW from FOX, Dec 23, 2026: https://youtu.be/9LiAtZPvmnQ",
 "9YkovO3fRac": "KTVU FOX 2, Dec 23, 2026: https://youtu.be/9YkovO3fRac", "Thm7BLiMAyE": "KPIX CBS News Bay Area, Jun 23, 2024: https://youtu.be/Thm7BLiMAyE",
 "NDa2g68M1Cg": "ABC7 News Bay Area, Jun 20, 2024: https://youtu.be/NDa2g68M1Cg", "s8YHHmdZcJA": "KTVU FOX 2, Jun 22, 2024: https://youtu.be/s8YHHmdZcJA", "RSjD4Bk8aYs": "KTVU FOX 2, Jun 21, 2024: https://youtu.be/RSjD4Bk8aYs"}
SUM = {1: "Oakland may reconsider its recycling franchise contract after a federal jury convicted the CEO of its recycling provider. On Dec. 22, 2026 a jury convicted former Oakland Mayor Sheng Thao, her partner Andre Jones, and businessmen David Duong and Andy Duong of bribery and fraud offenses. The Justice Department says the evidence showed Thao promised to extend the City's contract with the Duongs' recycling company; in exchange the Duongs funded a $75,000 negative mailer campaign and paid $95,000 to Jones for a no-show job with their housing company. On Dec. 29, 2026 KTVU reported that Mayor Barbara Lee's office said city leadership, in consultation with the City Attorneys' office, is weighing the verdict and whether to reconsider the contract with California Waste Solutions. A post-trial motion is expected in January; no sentencing date has been set.",
       2: "A federal jury convicted all four defendants in the Oakland bribery trial on 23 of 25 counts (KTVU). Former Mayor Sheng Thao was convicted on all 6 counts she faced and Andy Duong on all 7; Andre Jones and David Duong were convicted on 5 counts each and acquitted of honest services mail fraud, KTVU reported. KTVU also reported that all four were allowed to go home after the verdict although the judge could have remanded them. A post-trial motion is expected in January; no sentencing date has been set. KTVU reported that defense attorneys said they would fight the convictions."}
TAGS = {1: ["Sheng Thao", "Oakland", "California Waste Solutions", "David Duong", "recycling contract", "bribery", "Justice Department", "court case", "true crime", "news"],
        2: ["Sheng Thao", "Oakland", "Andy Duong", "David Duong", "Andre Jones", "bribery trial", "verdict", "Justice Department", "court case", "true crime"]}
at = {1: "2027-01-03T23:00:00Z", 2: "2027-01-04T15:00:00Z"}
Q = {1: "Should Oakland keep its recycling contract after the verdict? Tell us in the comments.", 2: "Should the defendants have been taken into custody right after the verdict? Tell us in the comments."}
os.makedirs("upload", exist_ok=True)
for n in (1, 2):
    s = json.load(open(f"short{n}.json")); used = {}
    for l in s["lines"]:
        sc = l.get("scene", {})
        if sc.get("type") == "clip":
            v = os.path.basename(sc["file"])[:-4].rsplit("_", 1)[0]; used[v] = FOOT[v]
    d = (SUM[n] + "\n\nSheng Thao Oakland bribery trial verdict Justice Department court case news.\n\nSources:\n- DOJ U.S. Attorney's Office, N.D. Cal., Dec. 22, 2026: https://www.justice.gov/usao-ndca/pr/former-oakland-mayor-sheng-thao-thaos-longtime-partner-and-two-local-businessmen-0\n- KTVU FOX 2, Dec. 29, 2026: https://www.ktvu.com/news/oakland-may-reevaluate-contract-city-recycling-provider-following-sheng-thao-trial\n- KTVU FOX 2, Dec. 22, 2026: https://www.ktvu.com/news/jury-reaches-verdict-corruption-trial-ex-oakland-mayor-sheng-thao\n\nOn-screen cards: re-typeset verbatim excerpts of the DOJ press release (U.S. government work).\n\nNews footage (labelled with outlet and posting date, short excerpts under our own narration; some clips are from 2024 coverage):\n" + "\n".join(used.values()) +
         "\n\nEvery quotation is verbatim from the source shown. Narration uses a synthetic voice. SWORN is an independent channel and is not affiliated with any court or government agency.\n\n" + Q[n])
    assert len(d.encode()) < 4900 and "<" not in d and ">" not in d
    m = dict(channel="sworn", categoryId="27", title=s["title"], description=d, tags=TAGS[n], publishAt=at[n], type="short", comment=Q[n])
    json.dump(m, open(f"upload/s{n}.json", "w"), indent=1, ensure_ascii=False); print(n, len(m["title"]), len(d.encode()))
