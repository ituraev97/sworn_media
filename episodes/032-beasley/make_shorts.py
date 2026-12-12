import json, os, datetime
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); HL = json.load(open(os.path.join(HERE, "hl.json"))); POOL = {c["name"]: c for c in json.load(open(os.path.join(HERE, "footage_pool.json")))}
SKIP = set(json.load(open(os.path.join(HERE, "skip.json")))) if os.path.exists(os.path.join(HERE, "skip.json")) else set()
def hookimg(name, key, key2=None, extra=0.0, y=720):
    img, a, b = HL[key]
    if key2: b = HL[key2][2]
    im = Image.open(f"{HERE}/img/{img}.jpg").convert("RGB"); w, h = im.size
    y0 = max(0, int((a - 0.01 - extra) * h)); y1 = min(h, int((b + 0.01 + extra) * h)); crop = im.crop((0, y0, w, y1))
    s = 1020 / crop.width; crop = crop.resize((1020, max(1, int(crop.height * s))))
    bg = Image.new("RGB", (1080, 1920), (11, 11, 13)); bg.paste(crop, (30, y)); bg.save(f"{HERE}/img/{name}.jpg", quality=90)
hookimg("h_lead", "plea_lead", None, 0.0, 700); hookimg("h_games", "plea_g1", "plea_g3", 0.0, 620); hookimg("h_scheme", "plea_scheme", None, 0.0, 700); hookimg("h_head", "plea_head", "plea_lead", 0.0, 640)
def lab(n):
    c = POOL[n]; d = datetime.date.fromisoformat(c["date"]); return f"Source: {c['outlet']} · video posted {d.strftime('%b')} {d.day}, {d.year}"
def pick(vid, w=1):
    base = vid.replace("-", "x").replace("_", "y")
    for k in [w, 1, 2, 3, 4]:
        n = f"{base}_{k}"
        if n in POOL and n not in SKIP: return n
    raise KeyError(vid)
def clip(vid, w=1, frm=3.0): n = pick(vid, w); return dict(type="clip", file=f"footage/{n}.mp4", **{"from": frm}, label=lab(n))
def L(say, scene=None, show=None, tone="normal"):
    d = {"say": say, "tone": tone}
    if show: d["show"] = show
    if scene: d["scene"] = scene
    return d
def hook(img, **kw):
    d = dict(type="hook", img=f"img/{img}.jpg", pos="50% 0%", zoom=1.0); d.update(kw); return d
END = dict(type="end", cta="FULL CASE ON THE CHANNEL")
shorts = [
 {"title": "Malik Beasley Pleads Guilty: He Fixed His Own NBA Stats #shorts", "template": "number reveal (plea, footage-led)",
  "lines": [
   L("Malik Beasley, a nine-year N-B-A veteran, pleaded guilty on December ninth to a scheme to fix his own performance in games for bribes.", hook("h_lead", tag="PLEADED GUILTY · DEC 9, 2026", number="PLEADED GUILTY", label="FORMER NBA PLAYER MALIK BEASLEY"), show="Malik Beasley, a nine-year NBA veteran, pleaded guilty on December ninth to a scheme to fix his own performance in games for bribes.", tone="hype"),
   L("The Justice Department says he told a former teammate in advance whether he would underperform, or overperform, on his betting statistics.", clip("NVb-0a4Ah70", 1, 6.0)),
   L("The bribes, it says, typically came as gambling debts reduced or paid off.", clip("kgPQupWuXp8", 1, 2.0)),
   L("Wagers on his fixed performance totaled hundreds of thousands of dollars.", clip("ibapAbxN1rA", 1, 2.0)),
   L("The government estimates twenty-four to thirty months in prison, L-A Magazine reported.", clip("GRDyiem-XB0", 1, 2.0), show="The government estimates 24 to 30 months in prison, L.A. Magazine reported."),
   L("Is that enough?", END),
  ]},
 {"title": "3 Games, 3 Dates: What Beasley Admitted Fixing #shorts", "template": "document-led · plea release games",
  "lines": [
   L("January twenty-sixth. February twenty-seventh. March tenth. Three Bucks games, from the Justice Department's release.", hook("h_games", tag="DOJ RELEASE · DEC 9, 2026", number="3 GAMES", label="BUCKS · 2024"), show="January 26. February 27. March 10. Three Bucks games, from the Justice Department's release.", tone="hype"),
   L("Cavaliers. Beasley told Davis he intended to underperform on rebounding.", clip("eusGoSXxN-Q", 1, 4.0)),
   L("Hornets. Underperform on points, overperform on rebounds.", clip("BIWDY1y0hYw", 1, 5.0)),
   L("Clippers. Overperform on rebounding. Many of the wagers, the release says, were successful.", clip("JyZwAjwR8r0", 1, 3.0)),
   L("These are three examples of several, the Justice Department says. Which game surprises you most?", END),
  ]},
 {"title": "Cameos, Then Guilty: Malik Beasley's Plea Day #shorts", "template": "timeline · plea day details",
  "lines": [
   L("One forty-four p.m. Malik Beasley finishes recording a Cameo video. The hearing was set for two thirty.", hook("h_head", tag="PLEA DAY · DEC 9, 2026", number="1:44 PM", label="LAST CAMEO · HEARING AT 2:30"), show="1:44 p.m. Malik Beasley finishes recording a Cameo video. The hearing was set for two thirty.", tone="hype"),
   L("Front Office Sports reported he had recorded several that day.", clip("gzcmYiyR2pc", 1, 4.0)),
   L("In court, L-A Magazine reported, he said he'd had champagne and orange juice at seven thirty that morning.", clip("TArBTJPO79I", 1, 4.0), show="In court, L.A. Magazine reported, he said he'd had champagne and orange juice at 7:30 that morning."),
   L("The government and the judge agreed the hearing could go on. He pleaded guilty to wire fraud conspiracy.", clip("fm0JFHpoWvE", 1, 5.0)),
   L("Full story on the channel.", END),
  ]},
 {"title": "The Gatekeeper: Ed Davis Pleaded Guilty a Day Later #shorts", "template": "trailer · document list",
  "lines": [
   L("Beasley's former teammate Ed Davis was known to the other defendants as his, quote, gatekeeper.", hook("h_scheme", tag="DOJ RELEASE · DEC 9, 2026", number="GATEKEEPER", label="ED DAVIS · BEASLEY'S FORMER TEAMMATE"), tone="hype"),
   L("The Justice Department says Davis passed Beasley's plans to co-conspirators, who placed wagers on his performance.", clip("qpaNlOK3GR4", 1, 6.0)),
   L("The next day, December tenth, Davis pleaded guilty to wire fraud conspiracy too.", clip("kgPQupWuXp8", 1, 8.0)),
   L("Both are now waiting for sentencing. Full story on the channel.", END),
  ]},
]
for i, s in enumerate(shorts, 1):
    json.dump(s, open(os.path.join(HERE, f"short{i}.json"), "w"), indent=1, ensure_ascii=False)
    print(i, len(s["title"]), s["title"], sum(len(l["say"].split()) for l in s["lines"]), "words")
