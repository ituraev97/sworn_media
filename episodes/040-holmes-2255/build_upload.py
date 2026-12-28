import json, os
H = os.path.dirname(os.path.abspath(__file__)); os.chdir(H)
src = open("make_shorts.py").read().split("F = \"/usr")[0].split("def avail")[0]; exec(src.replace("import json, os, datetime, textwrap", "import json, os, datetime, textwrap"))
SUM = {1: "On Dec. 17, 2026 Elizabeth Holmes's lawyers filed a motion under 28 U.S.C. § 2255 asking the court to vacate her conviction or hold an evidentiary hearing. The motion (a defense filing; its claims are allegations, not findings) says a third party preserved 17.9 terabytes of Theranos data, more than 28 million files, that the jury never saw. In a Dec. 18 request for more time, prosecutors call the motion untimely; the motion argues it is timely. A status conference was set for Dec. 29, 2026 in San Jose.",
       2: "Prosecutors' Dec. 18, 2026 filing calls Elizabeth Holmes's § 2255 motion to vacate her conviction \"untimely\" and asks for until Feb. 19, 2027 to respond. Holmes's motion argues it is timely, with a deadline of March 23, 2027. Judge Edward Davila stayed the briefing deadlines pending a Dec. 29, 2026 status conference."}
at = {1: "2026-12-29T16:00:00Z", 2: "2026-12-30T15:00:00Z"}
os.makedirs("upload", exist_ok=True)
for n in (1, 2):
    s = json.load(open(f"short{n}.json")); used = {}
    for l in s["lines"]:
        sc = l.get("scene", {})
        if sc.get("type") == "clip":
            v = os.path.basename(sc["file"])[:-4].rsplit("_", 1)[0]; used[v] = META[v]
    fl = "\n".join(f"{o}, posted {d}: https://youtu.be/{v}" for v, (o, d, g) in used.items())
    d = (SUM[n] + "\n\nElizabeth Holmes Theranos 2255 motion vacate conviction court case news.\n\nSources (court filings, U.S. District Court N.D. Cal., case 5:18-cr-00258-EJD):\n- Dkt. 1819, Defendant's Section 2255 motion, filed Dec. 17, 2026\n- Dkt. 1825, clerk's notice setting status conference, Dec. 18, 2026\n- Dkt. 1826, United States' motion for extension of time, Dec. 18, 2026\n- Dkt. 1828, order staying briefing deadlines, Dec. 18, 2026\nCopies: https://archive.org/details/gov.uscourts.cand.327949\n\nNews footage (archival clips are labelled with their posting date, short clips under our own narration):\n" + fl +
         "\n\nClaims in the motion are the defense's allegations, not findings of the court. Every quotation is verbatim from the source shown. Narration uses a synthetic voice. SWORN is an independent channel and is not affiliated with any court or government agency.\n\nDo you think the motion is timely? Tell us in the comments.")
    assert len(d.encode()) < 4900 and "<" not in d and ">" not in d
    m = dict(channel="sworn", categoryId="27", title=s["title"], description=d, tags=["Elizabeth Holmes", "Theranos", "2255 motion", "vacate conviction", "federal court", "court case", "true crime", "news", "28 million files"], publishAt=at[n], type="short", comment="Do you think her motion is timely? Tell us below.")
    json.dump(m, open(f"upload/s{n}.json", "w"), indent=1, ensure_ascii=False); print(n, len(m["title"]), len(d.encode()))
