import json, os
H = os.path.dirname(os.path.abspath(__file__)); os.chdir(H)
src = open("make_shorts.py").read().split("def avail")[0]; exec(src.replace("HERE = os.path.dirname(os.path.abspath(__file__))", "HERE=H"))
FOOT = {"rMBnKnd6UtU": "ABC15 Arizona, Nov 21 2025: https://youtu.be/rMBnKnd6UtU", "Kg7BTKBYZPM": "ABC15 Arizona, Nov 21 2025: https://youtu.be/Kg7BTKBYZPM",
        "pOxPShJPbgM": "ABC15 Arizona, Jun 21 2025: https://youtu.be/pOxPShJPbgM", "9IHyeFiTHh0": "12 News, Jun 20 2025: https://youtu.be/9IHyeFiTHh0",
        "NN-UVIDslMM": "AZPhoenixToday, Dec 19 2025: https://youtu.be/NN-UVIDslMM", "93hbHRtnP-Q": "ABC15 Arizona (trial coverage): https://youtu.be/93hbHRtnP-Q"}
SUM = {1: "Stephanie Hockridge, a former Phoenix TV news anchor and co-founder of the Paycheck Protection Program lender service provider Blueacorn, lost her appeal: on Dec. 24, 2026 the Fifth Circuit unanimously affirmed her conviction for conspiracy to commit wire fraud, her 10-year sentence and her restitution order (U.S. v. Hockridge, No. 25-11332). The Justice Department puts the fraud at more than $65 million. ABC15 reports she has not yet reported to prison and that her report date has been pushed to April 2027.",
       2: "A jury found Stephanie Hockridge, a former Phoenix TV news anchor and Blueacorn co-founder, not guilty on four wire fraud counts but convicted her of one count of conspiracy to commit wire fraud (June 20, 2025; maximum 20 years). She was sentenced to 10 years on Nov. 21, 2025. Her husband and co-founder Nathan Reis pleaded guilty and also received 10 years. On Dec. 24, 2026 the Fifth Circuit affirmed her conviction and sentence, rejecting more than a dozen challenges."}
TAGS = {1: ["Stephanie Hockridge", "Blueacorn", "PPP fraud", "former news anchor", "Fifth Circuit", "appeal denied", "10 years prison", "court case", "true crime", "news"],
        2: ["Stephanie Hockridge", "Blueacorn", "Nathan Reis", "PPP fraud", "former news anchor", "acquitted four counts", "10 year sentence", "court case", "true crime", "news"]}
at = {1: "2027-01-01T23:00:00Z", 2: "2027-01-02T15:00:00Z"}
Q = {1: "Should she be reporting to prison sooner? Tell us in the comments.", 2: "Four acquittals, ten years. Was it fair? Tell us in the comments."}
os.makedirs("upload", exist_ok=True)
for n in (1, 2):
    s = json.load(open(f"short{n}.json")); used = {}
    for l in s["lines"]:
        sc = l.get("scene", {})
        if sc.get("type") == "clip":
            v = os.path.basename(sc["file"])[:-4].rsplit("_", 1)[0]; used[v] = FOOT[v]
    fl = "\n".join(used.values())
    d = (SUM[n] + "\n\nStephanie Hockridge Blueacorn PPP fraud former news anchor Fifth Circuit appeal court case news.\n\nSources:\n- DOJ U.S. Attorney's Office N.D. Tex., Dec. 29, 2026: https://www.justice.gov/usao-ndtx/pr/appeals-rejected-former-tv-news-anchor-stephanie-hockridge-and-husband-nathan-reis\n- DOJ Office of Public Affairs, Jun. 23, 2025 (conviction): https://www.justice.gov/opa/pr/founder-lender-service-convicted-role-multimillion-dollar-ppp-fraud-scheme\n- DOJ U.S. Attorney's Office N.D. Tex., Nov. 24, 2025 (sentence): https://www.justice.gov/usao-ndtx/pr/co-founder-paycheck-protection-program-lender-service-provider-sentenced-10-years\n- United States v. Hockridge, No. 25-11332 (5th Cir. Dec. 24, 2026)\n- ABC15 Arizona, Dec. 30, 2026: https://www.abc15.com/news/local-news/investigations/former-phoenix-news-anchor-convicted-in-blueacorn-fraud-case-remains-out-of-prison\n\nOn-screen documents: headings of the DOJ press releases above (U.S. government works, public domain).\n\nNews footage (archival clips labelled with source and posting date, short excerpts under our own narration):\n" + fl +
         "\n\nEvery quotation is verbatim from the source shown. Narration uses a synthetic voice. SWORN is an independent channel and is not affiliated with any court or government agency.\n\n" + Q[n])
    assert len(d.encode()) < 4900 and "<" not in d and ">" not in d
    m = dict(channel="sworn", categoryId="27", title=s["title"], description=d, tags=TAGS[n], publishAt=at[n], type="short", comment=Q[n])
    json.dump(m, open(f"upload/s{n}.json", "w"), indent=1, ensure_ascii=False); print(n, len(m["title"]), len(d.encode()))
