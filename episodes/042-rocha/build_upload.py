import json, os
H = os.path.dirname(os.path.abspath(__file__)); os.chdir(H)
src = open("make_shorts.py").read().split("def avail")[0]; exec(src.replace("HERE = os.path.dirname(os.path.abspath(__file__))", "HERE=H"))
FOOT = {"mj6_3KRYXkY": "USAO S.D. Fla. media briefing, Apr 16 2024: https://youtu.be/mj6_3KRYXkY", "OVV3hF6HO2M": "New York Post, Dec 4 2023: https://youtu.be/OVV3hF6HO2M",
        "cAuvAView4c": "CBS Miami, Dec 4 2023: https://youtu.be/cAuvAView4c"}
SUM = {1: "Victor Manuel Rocha, a former U.S. ambassador to Bolivia (2000-2002), admitted in April 2024 that he had secretly served as an agent of Cuban intelligence starting in or around 1973, and was sentenced to the statutory maximum of 15 years. On Dec. 29, 2026 the Justice Department announced that the U.S. District Court for the Southern District of Florida entered a judgment revoking the naturalization he obtained in 1978; the court found untrue his statement that he believed in the U.S. Constitution and form of government.",
       2: "Victor Manuel Rocha admitted in his April 2024 guilty plea that, beginning around 1973, he secretly supported Cuba's intelligence service. He became a U.S. citizen in 1978 and U.S. ambassador to Bolivia in 2000. Per the Justice Department, in 2022-2023 meetings with an undercover FBI agent posing as a Cuban intelligence officer he referred to the United States as \"the enemy\" and described his work as \"enormous ... More than a grand slam.\" He was sentenced to 15 years; on Dec. 29, 2026 DOJ announced a judgment revoking his citizenship."}
TAGS = {1: ["Victor Manuel Rocha", "Manuel Rocha", "Cuban spy", "ambassador to Bolivia", "citizenship revoked", "denaturalization", "FBI undercover", "court case", "true crime", "news"],
        2: ["Victor Manuel Rocha", "Manuel Rocha", "Cuba spy", "grand slam", "undercover FBI", "ambassador to Bolivia", "1973", "court case", "true crime", "news"]}
at = {1: "2026-12-31T23:00:00Z", 2: "2027-01-01T15:00:00Z"}
Q = {1: "Should a court be able to take citizenship back? Tell us below.", 2: "Was fifteen years enough? Tell us below."}
os.makedirs("upload", exist_ok=True)
for n in (1, 2):
    s = json.load(open(f"short{n}.json")); used = {}
    for l in s["lines"]:
        sc = l.get("scene", {})
        if sc.get("type") == "clip":
            v = os.path.basename(sc["file"])[:-4].rsplit("_", 1)[0]; used[v] = FOOT[v]
    fl = "\n".join(used.values())
    d = (SUM[n] + "\n\nVictor Manuel Rocha Cuban spy former ambassador citizenship revoked court case news.\n\nSources:\n- DOJ U.S. Attorney's Office S.D. Fla., Dec. 29, 2026: https://www.justice.gov/usao-sdfl/pr/justice-department-secures-revocation-us-citizenship-convicted-cuban-spy\n- DOJ Office of Public Affairs, Apr. 12, 2024 (plea and sentence): https://www.justice.gov/archives/opa/pr/former-us-ambassador-and-national-security-council-official-admits-secretly-acting-agent\n- United States v. Rocha, No. 1:23-cr-20464 (S.D. Fla.); denaturalization case No. 26-cv-23236\n\nImages: FBI undercover video stills from the DOJ affidavit in support of the criminal complaint (U.S. government work, public domain), via Wikimedia Commons: https://commons.wikimedia.org/wiki/File:FBI_undercover_footage_of_Manuel_Rocha.jpg\n\nNews footage (archival clips labelled with source and posting date, short excerpts under our own narration):\n" + fl +
         "\n\nEvery quotation is verbatim from the source shown. Narration uses a synthetic voice. SWORN is an independent channel and is not affiliated with any court or government agency.\n\n" + Q[n].replace(" Tell us below.", " Tell us in the comments."))
    assert len(d.encode()) < 4900 and "<" not in d and ">" not in d
    m = dict(channel="sworn", categoryId="27", title=s["title"], description=d, tags=TAGS[n], publishAt=at[n], type="short", comment=Q[n])
    json.dump(m, open(f"upload/s{n}.json", "w"), indent=1, ensure_ascii=False); print(n, len(m["title"]), len(d.encode()))
