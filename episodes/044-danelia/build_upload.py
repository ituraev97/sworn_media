import json, os
H = os.path.dirname(os.path.abspath(__file__)); os.chdir(H)
FOOT = {"BD1xhy5u3JA": "CBS New York, Jun 30 2025: https://youtu.be/BD1xhy5u3JA", "RzE_DC40D1U": "HHS-OIG (OIGatHHS), Jun 30 2025: https://youtu.be/RzE_DC40D1U",
        "5lU3XIXIXs4": "Drug Enforcement Administration, Jul 3 2025: https://youtu.be/5lU3XIXIXs4"}
SUM = {1: "Goga Danelia, 37, of the country of Georgia, pleaded guilty on Dec. 28, 2026 in the Southern District of Florida to conspiring to commit money laundering in connection with Operation Gold Rush. The Justice Department says he admitted laundering proceeds for a transnational criminal organization based in Russia and elsewhere; the scheme submitted nearly $3 billion in fraudulent Medicare claims for durable medical equipment, and at least about $12.5 million was paid to Centennial Med Supply LLC, which DOJ calls a fraudulent company linked to Danelia and a co-conspirator. He faces up to 20 years in prison; no sentencing date has been set. Photo: DOJ surveillance image published with the release (U.S. government work). Footage is archival B-roll from the June 2025 health care fraud takedown coverage and does not show Danelia.",
       2: "In June 2025 the Justice Department announced Operation Gold Rush, alleging a $10.6 billion scheme to bill Medicare for urinary catheters and other equipment using stolen identities of over one million Americans. DOJ said Medicare was scheduled to pay about $4.45 billion and all but about $41 million was prevented, while Medicare supplemental insurers paid about $900 million. These are allegations as of June 30, 2025; the defendants charged in that announcement are presumed innocent unless and until convicted. Separately, Goga Danelia pleaded guilty on Dec. 28, 2026 to money laundering conspiracy in connection with Operation Gold Rush; his case involves nearly $3 billion in claims, not the figures above."}
TAGS = {1: ["Goga Danelia", "Operation Gold Rush", "Medicare fraud", "money laundering", "guilty plea", "Justice Department", "court case", "true crime", "news"],
        2: ["Operation Gold Rush", "Medicare fraud", "$10.6 billion", "stolen identities", "Justice Department", "Goga Danelia", "court case", "true crime", "news"]}
at = {1: "2027-01-02T23:00:00Z", 2: "2027-01-03T15:00:00Z"}
Q = {1: "Up to 20 years for laundering money from a nearly $3 billion Medicare scheme. What should the sentence be? Tell us in the comments.", 2: "Could you spot a fake claim on your own Medicare statement? Tell us in the comments."}
os.makedirs("upload", exist_ok=True)
for n in (1, 2):
    s = json.load(open(f"short{n}.json")); used = {}
    for l in s["lines"]:
        sc = l.get("scene", {})
        if sc.get("type") == "clip":
            v = os.path.basename(sc["file"])[:-4].rsplit("_", 1)[0]; used[v] = FOOT[v]
    fl = "\n".join(used.values())
    d = (SUM[n] + "\n\nGoga Danelia Operation Gold Rush Medicare fraud guilty plea money laundering Justice Department court case news.\n\nSources:\n- DOJ Office of Public Affairs, Dec. 28, 2026: https://www.justice.gov/opa/pr/georgian-national-pleads-guilty-money-laundering-connection-operation-gold-rush\n- DOJ Office of Public Affairs, Jun. 30, 2025: https://www.justice.gov/opa/pr/national-health-care-fraud-takedown-results-324-defendants-charged-connection-over-146\n\nOn-screen images: DOJ surveillance photo and press-release headline (U.S. government works, public domain).\n\nArchival footage (labelled with source and posting date, short excerpts under our own narration):\n" + fl +
         "\n\nEvery quotation is verbatim from the source shown. Narration uses a synthetic voice. SWORN is an independent channel and is not affiliated with any court or government agency.\n\n" + Q[n])
    assert len(d.encode()) < 4900 and "<" not in d and ">" not in d
    m = dict(channel="sworn", categoryId="27", title=s["title"], description=d, tags=TAGS[n], publishAt=at[n], type="short", comment=Q[n])
    json.dump(m, open(f"upload/s{n}.json", "w"), indent=1, ensure_ascii=False); print(n, len(m["title"]), len(d.encode()))
