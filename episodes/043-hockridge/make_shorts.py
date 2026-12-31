import json, os, datetime
from PIL import Image, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__))
W = os.environ.get("W043", "/home/claude/work/043")
SKIP = set(json.load(open(f"{HERE}/skip.json")))
META = {  # video id -> (outlet, date posted, group)
 "rMBnKnd6UtU": ("ABC15 Arizona", "2025-11-21", "A15"), "Kg7BTKBYZPM": ("ABC15 Arizona", "2025-11-21", "A15"),
 "pOxPShJPbgM": ("ABC15 Arizona", "2025-06-21", "A15J"), "9IHyeFiTHh0": ("12 News", "2025-06-20", "A15J"),
 "NN-UVIDslMM": ("AZPhoenixToday", "2025-12-19", "RS"), "93hbHRtnP-Q": ("ABC15 Arizona", "2026-10-18", "A15")}
PREF = json.load(open(f"{HERE}/pref.json")) if os.path.exists(f"{HERE}/pref.json") else {}
def avail():
    fd = f"{W}/footage"
    return sorted(f[:-4] for f in os.listdir(fd) if f.endswith(".mp4")) if os.path.isdir(fd) else []
AV = [n for n in avail() if n not in SKIP and n.rsplit("_", 1)[0] in META]
if not AV: AV = [f"{v}_{i}" for v in META for i in range(1, 11)]
_USED = {"93hbHRtnP-Q_7"}
def pick(grp, w=0):
    names = [n for n in AV if META[n.rsplit("_", 1)[0]][2] == grp and n not in _USED]
    pl = PREF.get(grp, [])
    names.sort(key=lambda n: (pl.index(n) if n in pl else 99, n.rsplit("_", 1)[0], int(n.rsplit("_", 1)[1])))
    n = names[w % len(names)]; _USED.add(n); return n
def lab(n):
    o, d, _ = META[n.rsplit("_", 1)[0]]; d = datetime.date.fromisoformat(d); return "ARCHIVE \u00b7 " + f"Source: {o} \u00b7 {d.strftime('%b')} {d.day}, {d.year}"
def clip(grp, w=0, frm=1.0): n = pick(grp, w); return dict(type="clip", file=f"footage/{n}.mp4", **{"from": frm}, label=lab(n))
def clipn(n, frm=1.0): return dict(type="clip", file=f"footage/{n}.mp4", **{"from": frm}, label=lab(n))
def hookimg(src, out, top=420):
    im = Image.open(f"{HERE}/img/{src}").convert("RGB")
    bg = im.resize((1080, 1920)).filter(ImageFilter.GaussianBlur(40))
    w = 1080; h = int(im.height * w / im.width); ph = im.resize((w, h))
    bg.paste(ph, (0, top)); bg.save(f"{HERE}/img/{out}", quality=90)
hookimg("doc_1229.jpg", "h_appeal.jpg"); hookimg("doc_1124.jpg", "h_sentence.jpg")
def L(say, scene=None, show=None, tone="normal"):
    d = {"say": say, "tone": tone}
    if show: d["show"] = show
    if scene: d["scene"] = scene
    return d
def hook(img, **kw):
    d = dict(type="hook", img=f"img/{img}.jpg", pos="50% 0%", zoom=1.0); d.update(kw); return d
END = dict(type="end", cta="WHAT'S YOUR VERDICT?")
shorts = [
 {"title": "Ex-TV Anchor Hockridge Loses Appeal: 10 Years in Prison #shorts", "template": "DOJ release hook + ABC15 news footage",
  "lines": [
   L("A former TV news anchor just lost her appeal. Ten years in federal prison, in a pandemic loan fraud the Justice Department puts at more than sixty-five million dollars.", hook("h_appeal", tag="DOJ \u00b7 DEC. 29, 2026", number="10 YEARS", label="FIFTH CIRCUIT AFFIRMED \u00b7 DEC. 24"), show="A former TV news anchor just lost her appeal. 10 years in federal prison. DOJ puts the PPP fraud at over $65 million.", tone="hype"),
   L("Stephanie Hockridge co-founded Blueacorn in April twenty twenty, to help people get pandemic Paycheck Protection loans.", clip("A15"), show="Stephanie Hockridge co-founded Blueacorn in April 2020 to help people get pandemic Paycheck Protection loans."),
   L("The Justice Department says she and her co-conspirators fabricated payroll records, tax documents and bank statements.", clip("A15"), show="The Justice Department says she and her co-conspirators fabricated payroll records, tax documents and bank statements."),
   L("A jury convicted her in June twenty twenty-five. The sentence, ten years.", clip("A15J"), show="A jury convicted her in June 2025. The sentence: 10 years.", tone="hype"),
   L("On December twenty-fourth, the Fifth Circuit unanimously affirmed. No reversible error.", clip("A15"), show="Dec. 24: the Fifth Circuit unanimously affirmed. \u201cno reversible error.\u201d", tone="hype"),
   L("ABC15 reports she has not reported to prison. Her report date has been pushed to April twenty twenty-seven.", clip("A15", 1), show="ABC15 reports she remains out of prison; report date pushed to April 2027.", tone="hype"),
   L("Should she be reporting sooner?", END),
  ]},
 {"title": "Acquitted on 4 Counts, Sentenced to 10 Years: Hockridge #shorts", "template": "number hook (4 \u2192 1 \u2192 120) + ABC15 / 12 News footage",
  "lines": [
   L("Four counts, not guilty. One count, guilty. Ten years.", hook("h_sentence", tag="U.S. v. HOCKRIDGE \u00b7 N.D. TEX.", number="4 \u2192 1 \u2192 120", label="ACQUITTED \u00b7 CONVICTED \u00b7 MONTHS"), show="4 counts: not guilty. 1 count: guilty. 10 years.", tone="hype"),
   L("Stephanie Hockridge anchored the news at ABC15 in Phoenix, from twenty eleven to twenty eighteen.", clip("A15J"), show="Stephanie Hockridge anchored the news at ABC15 in Phoenix, 2011 to 2018."),
   L("Then she co-founded Blueacorn, a company that helped people apply for pandemic loans.", clip("A15"), show="Then she co-founded Blueacorn, a company that helped people apply for pandemic loans."),
   L("The jury found her not guilty of four wire fraud counts, but convicted her of conspiracy. The maximum was twenty years.", clip("A15J"), show="The jury found her not guilty of four wire fraud counts but convicted her of conspiracy. The maximum: 20 years.", tone="hype"),
   L("The judge gave her ten. Her husband, Nathan Reis, pleaded guilty and got ten too.", clipn("93hbHRtnP-Q_7"), show="The judge gave her 10. Her husband, Nathan Reis, pleaded guilty and got 10 too.", tone="hype"),
   L("Her appeal challenged venue, jury instructions and sentencing. The Fifth Circuit rejected them all.", clip("A15J"), show="Her appeal challenged venue, jury instructions and sentencing. The Fifth Circuit rejected them all."),
   L("Four acquittals, ten years. Fair?", END),
  ]},
]
for i, s in enumerate(shorts, 1):
    json.dump(s, open(os.path.join(HERE, f"short{i}.json"), "w"), indent=1, ensure_ascii=False)
    print(i, len(s["title"]), s["title"], sum(len(l["say"].split()) for l in s["lines"]), "words")
