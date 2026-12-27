import json, os, re
H = os.path.dirname(os.path.abspath(__file__)); os.chdir(H)
exec(open("make_shorts.py").read().split("F = \"/usr")[0].split("def avail")[0])  # META only
SUM = {1: "SantaCon founder Stefan Pildes pleaded guilty on Dec. 22, 2026 to one count of filing a false tax return (S.D.N.Y.). Prosecutors say at least about $790,000 in personal expenses went unreported as income; maximum 3 years in prison, sentencing March 30, 2027.",
       2: "The April 2026 indictment of SantaCon founder Stefan Pildes alleges that more than $1.4 million of about $2.7 million raised went into an account of an entity he controlled. In December he pleaded guilty only to a tax charge; his lawyer says that confirms he did not defraud attendees or participating bars.",
       3: "U.S. Attorney Jamie McDonald called it \"fraud disguised as a holiday charity\" when SantaCon founder Stefan Pildes pleaded guilty to filing a false tax return. His plea was to the tax count; he had pleaded not guilty to the April wire-fraud indictment."}
os.makedirs("upload", exist_ok=True)
at = {1: "2026-12-28T15:00:00Z", 2: "2026-12-28T23:00:00Z", 3: "2026-12-29T15:00:00Z"}
for n in (1, 2, 3):
    s = json.load(open(f"short{n}.json")); used = {}
    for l in s["lines"]:
        sc = l.get("scene", {})
        if sc.get("type") == "clip":
            v = os.path.basename(sc["file"])[:-4].rsplit("_", 1)[0]; used[v] = META[v]
    fl = "\n".join(f"{o}, posted {d}: https://youtu.be/{v}" for v, (o, d, g) in used.items())
    d = (SUM[n] + "\n\nSantaCon Stefan Pildes guilty plea false tax return SDNY court case.\n\nSources:\n- U.S. Attorney's Office SDNY / IRS-CI release, Dec. 22, 2026: https://www.irs.gov/node/169106\n- U.S. Attorney's Office SDNY / IRS-CI release, Apr. 15, 2026: https://www.irs.gov/node/159381\n- ABC News, Dec. 22, 2026: https://www.wdbo.com/news/national/santacon-founder-stefan-pildes-pleads-guilty-federal-court/C6U5PSXG34ZPLFQ3KRREV7COWE/\n\nReal footage (news reports, short clips under our own narration):\n" + fl +
         "\n\nAllegations are labelled as such; an indictment is not evidence of guilt. Every quotation is verbatim from the source shown. Narration uses a synthetic voice. SWORN is an independent channel and is not affiliated with any court or government agency.\n\nWas the plea enough? Tell us in the comments.")
    assert len(d.encode()) < 4900 and "<" not in d and ">" not in d
    m = dict(channel="sworn", categoryId="27", title=s["title"], description=d, tags=["SantaCon", "Stefan Pildes", "guilty plea", "tax fraud", "charity fraud", "SDNY", "court case", "true crime", "federal court", "news"], publishAt=at[n], type="short", comment="Was the plea enough? Tell us below.")
    json.dump(m, open(f"upload/s{n}.json", "w"), indent=1, ensure_ascii=False); print(n, len(m["title"]), len(d.encode()))
