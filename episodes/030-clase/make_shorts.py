import json, os
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); HL = json.load(open(os.path.join(HERE, "hl.json")))
def hookimg(name, key, extra=0.0, y=720):
    img, a, b = HL[key]; im = Image.open(f"{HERE}/img/{img}.jpg").convert("RGB"); w, h = im.size
    y0 = max(0, int((a - 0.01 - extra) * h)); y1 = min(h, int((b + 0.01 + extra) * h)); crop = im.crop((0, y0, w, y1))
    s = 1020 / crop.width; crop = crop.resize((1020, max(1, int(crop.height * s))))
    bg = Image.new("RGB", (1080, 1920), (11, 11, 13)); bg.paste(crop, (30, y)); bg.save(f"{HERE}/img/{name}.jpg", quality=90)
hookimg("h_horse", "horse", 0.0); hookimg("h_redsox", "redsox", 0.0, 760); hookimg("h_max", "max", 0.0, 700); hookimg("h_apr", "apr12img", 0.0, 760)
def clip(n, frm, label): return dict(type="clip", file=f"footage/{n}.mp4", **{"from": frm}, label=label)
def L(say, scene=None, show=None, tone="normal"):
    d = {"say": say, "tone": tone}
    if show: d["show"] = show
    if scene: d["scene"] = scene
    return d
def hook(img, **kw):
    d = dict(type="hook", img=f"img/{img}.jpg", pos="50% 0%", zoom=1.0); d.update(kw); return d
NB = "Source: NBC News · verdict-day video posted Dec 7, 2026"
CB = "Source: CBS News · verdict-day video posted Dec 7, 2026"
AB = "Source: ABC News · verdict-day video posted Dec 7, 2026"
FX = "Source: LiveNOW from FOX · video posted Dec 8, 2026"
W5 = "Source: News 5 Cleveland · video posted Dec 7, 2026"
WK = "Source: WKYC Channel 3 · video posted Dec 7, 2026"
EP = "Source: ESPN · video posted Nov 10, 2025"
AP = "Source: AP Archive · video posted Nov 7, 2026"
END = dict(type="end", cta="FULL CASE ON THE CHANNEL")
shorts = [
 {"title": "Emmanuel Clase Guilty on All 4 Counts: The Pitch Verdict #shorts", "template": "number reveal (verdict, footage-led)",
  "lines": [
   L("A Brooklyn jury just convicted Guardians closer Emmanuel Clase on all four counts.", hook("h_redsox", tag="BROOKLYN JURY · DEC 7, 2026", number="4 COUNTS", label="CLASE: GUILTY|ORTIZ: GUILTY ON ONE"), show="A Brooklyn jury just convicted Guardians closer Emmanuel Clase on all 4 counts.", tone="hype"),
   L("Wire fraud conspiracy, bribery, money laundering.", clip("nbc_verdict_01", 4.0, NB)),
   L("Prosecutors said he threw pitches into the dirt so bettors won at least four hundred thousand dollars.", clip("cbs_verdict_01", 5.0, CB), show="Prosecutors said he threw pitches into the dirt so bettors won at least $400,000."),
   L("His teammate Luis Ortiz was convicted on one count and acquitted on three.", clip("abc_verdict_01", 3.0, AB)),
   L("Clase's statutory maximums add up to sixty-five years. A judge will set the sentence.", clip("fox_verdict_01", 8.0, FX), show="Clase's statutory maximums add up to 65 years. A judge will set the sentence.", tone="hype"),
   L("Should a rigged pitch mean years in prison?", END),
  ]},
 {"title": "\"Payment for a Horse\": Indictment Quotes Clase Audio #shorts", "template": "document-led · indictment quote",
  "lines": [
   L("Payment for a horse. That is what the indictment says Emmanuel Clase told teammate Luis Ortiz to say about the money.", hook("h_horse", tag="INDICTMENT · TRANSLATED FROM SPANISH", number="“A HORSE”", label="WHAT THE MONEY WAS FOR"), tone="hype"),
   L("The indictment says bettors agreed to pay Ortiz about five thousand dollars to throw one ball.", clip("espnmlb_plea_01", 5.0, "Source: ESPN MLB · video posted Nov 12, 2025"), show="The indictment says bettors agreed to pay Ortiz about $5,000 to throw one ball."),
   L("It says Clase told him, if asked, say it was payment for a horse.", clip("espn_indict_02", 6.0, EP)),
   L("A jury found Ortiz guilty of money laundering conspiracy. It acquitted him of the other three counts.", clip("news5_verdict_01", 2.0, W5)),
   L("Would you believe the horse?", END),
  ]},
 {"title": "$58,000 on One Pitch: Clase Indictment, Then a Guilty Verdict #shorts", "template": "number-first · indictment screenshot",
  "lines": [
   L("Fifty-eight thousand dollars on one pitch. That is what the indictment says bettors won on a Clase pitch in June twenty twenty-three.", hook("h_redsox", tag="BOSTON RED SOX · JUNE 7, 2023", number="$58,000", label="ONE PITCH|CLASE INDICTMENT"), show="$58,000 on one pitch. That is what the indictment says bettors won on a Clase pitch in June 2023.", tone="hype"),
   L("The indictment includes a video screenshot, the ball boxed in red, low in the dirt.", clip("espn_indict_03", 8.0, EP)),
   L("It says bettors wagered the pitch would be a ball and slower than ninety-four point nine five.", clip("nbc_indict_01", 4.0, "Source: NBC News · video posted Nov 10, 2025"), show="It says bettors wagered the pitch would be a ball and slower than 94.95 mph."),
   L("On December seventh, a jury convicted Clase on all four counts.", clip("wkyc_verdict_01", 3.0, WK), show="On December 7, a jury convicted Clase on all four counts.", tone="hype"),
   L("Is one pitch ever just a pitch?", END),
  ]},
 {"title": "Clase's Counts Carry Up to 65 Years #shorts", "template": "number math · trailer",
  "lines": [
   L("Sixty-five years. That is what the statutory maximums add up to for Emmanuel Clase after his conviction.", hook("h_max", tag="CLASE · STATUTORY MAXIMUMS", number="65 YEARS", label="NOT A SENTENCE|A JUDGE DECIDES"), show="65 years. That is what the statutory maximums add up to for Emmanuel Clase after his conviction.", tone="hype"),
   L("Twenty years for each fraud conspiracy count, five for bribery, twenty for money laundering.", clip("fox_verdict_02", 6.0, FX), show="20 years for each fraud conspiracy count, 5 for bribery, 20 for money laundering."),
   L("No sentencing date has been reported. Both pitchers were free on bond.", clip("cbs_verdict_02", 3.0, CB)),
   L("Full story on the channel.", END),
  ]},
]
for i, s in enumerate(shorts, 1):
    json.dump(s, open(os.path.join(HERE, f"short{i}.json"), "w"), indent=1, ensure_ascii=False)
    print(i, len(s["title"]), s["title"], sum(len(l["say"].split()) for l in s["lines"]), "words")
