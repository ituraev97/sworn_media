import json, os, datetime, textwrap
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
W = os.environ.get("W041", "/home/claude/work/041")
SKIP = set(json.load(open(f"{HERE}/skip.json")))
META = {  # video id -> (outlet, date posted, group)
 "4aUAT5mORKg": ("CBS Miami", "2020-02-19", "C20"), "Aq7D3g20Pk8": ("WPLG Local 10", "2020-02-19", "C20")}
def avail():
    fd = f"{W}/footage"
    return sorted(f[:-4] for f in os.listdir(fd) if f.endswith(".mp4")) if os.path.isdir(fd) else []
AV = [n for n in avail() if n not in SKIP and n.rsplit("_", 1)[0] in META]
if not AV: AV = [f"{v}_{i}" for v in META for i in (1, 2, 3, 4)]
_USED = set()
def pick(grp, w=0):
    names = [n for n in AV if META[n.rsplit("_", 1)[0]][2] == grp and n not in _USED]
    names.sort(key=lambda n: (n.rsplit("_", 1)[1], n)); n = names[w % len(names)]; _USED.add(n); return n
def lab(n):
    o, d, _ = META[n.rsplit("_", 1)[0]]; d = datetime.date.fromisoformat(d); return ("ARCHIVE \u00b7 " if d.year < 2026 else "") + f"Source: {o} \u00b7 video posted {d.strftime('%b')} {d.day}, {d.year}"
def clip(grp, w=0, frm=1.0): n = pick(grp, w); return dict(type="clip", file=f"footage/{n}.mp4", **{"from": frm}, label=lab(n))
F = "/usr/share/fonts/truetype/dejavu/"
def card(name, head, body, foot, big=False):
    os.makedirs(f"{HERE}/img", exist_ok=True)
    bg = Image.new("RGB", (1080, 1920), (11, 11, 13)); d = ImageDraw.Draw(bg)
    d.rectangle((60, 520, 1020, 1000), fill=(243, 238, 227))
    fh = ImageFont.truetype(F + "DejaVuSans-Bold.ttf", 28); fb = ImageFont.truetype(F + ("DejaVuSerif-Bold.ttf" if big else "DejaVuSerif.ttf"), 40); ff = ImageFont.truetype(F + "DejaVuSans.ttf", 21)
    y = 545; d.text((95, y), head, font=fh, fill=(150, 20, 40)); y += 55
    for ln in body:
        for w in textwrap.wrap(ln, 34 if big else 40): d.text((95, y), w, font=fb, fill=(20, 24, 40)); y += (52 if big else 50)
        y += 8
    fl = textwrap.wrap(foot, 78)
    for k, w in enumerate(fl): d.text((95, 1000 - 14 - 26 * (len(fl) - k)), w, font=ff, fill=(90, 90, 100))
    bg.save(f"{HERE}/img/{name}.jpg", quality=90)
card("h_pardon", "EXECUTIVE GRANT OF CLEMENCY \u00b7 DEC. 2026", ["JUDITH NEGRON", "\u201cA FULL AND UNCONDITIONAL PARDON\u201d", "United States v. Negron, 1:10-CR-20767"], "RE-TYPESET FROM THE GRANT DOCUMENT PUBLISHED BY THE DOJ OFFICE OF THE PARDON ATTORNEY. THE DAY OF THE MONTH IS ILLEGIBLE IN THE COPY.", big=True)
card("h_duran", "EXECUTIVE GRANT OF CLEMENCY \u00b7 2025", ["LAWRENCE DURAN", "\u201c\u2026IMMEDIATE COMMUTATION OF HIS ENTIRE SENTENCE TO TIME SERVED WITH NO FURTHER FINES, RESTITUTION, PROBATION, OR OTHER CONDITIONS\u201d", "United States v. Duran, 1:10-cr-20767"], "RE-TYPESET FROM THE GRANT DOCUMENT PUBLISHED BY THE DOJ OFFICE OF THE PARDON ATTORNEY.")
def L(say, scene=None, show=None, tone="normal"):
    d = {"say": say, "tone": tone}
    if show: d["show"] = show
    if scene: d["scene"] = scene
    return d
def hook(img, **kw):
    d = dict(type="hook", img=f"img/{img}.jpg", pos="50% 0%", zoom=1.0); d.update(kw); return d
END = dict(type="end", cta="WHAT'S YOUR VERDICT?")
shorts = [
 {"title": "Judith Negron: 35 Years, $205M Fraud, Then a Pardon #shorts", "template": "number + grant document card + archive news footage",
  "lines": [
   L("Thirty-five years in a two hundred and five million dollar Medicare billing fraud. In December, President Trump pardoned her.", hook("h_pardon", tag="DOJ CLEMENCY RECORD \u00b7 DEC. 2026", number="35 YEARS \u2192 PARDON", label="UNITED STATES v. NEGRON \u00b7 $205M MEDICARE BILLING FRAUD"), show="35 years in a $205 million Medicare billing fraud. In December, President Trump pardoned her.", tone="hype"),
   L("Judith Negron owned a Miami mental health company. A jury convicted her on twenty-four felony counts.", clip("C20"), show="Judith Negron owned a Miami mental health company. A jury convicted her on 24 felony counts."),
   L("The Justice Department said the company billed Medicare more than two hundred and five million dollars for unnecessary or illegitimate services.", clip("C20"), show="DOJ: the company billed Medicare more than $205 million for unnecessary or illegitimate services.", tone="hype"),
   L("In twenty twenty, Trump commuted her sentence after she served eight years, then the rest of her supervised release.", clip("C20"), show="2020: Trump commuted her sentence after she served 8 years, then the rest of her supervised release."),
   L("December twenty twenty-six: a full and unconditional pardon.", clip("C20"), show="December 2026: \u201ca full and unconditional pardon\u201d.", tone="hype"),
   L("Does a pardon change what the jury found?", END),
  ]},
 {"title": "50 Years and 35 Years: Both Got Clemency, $205M Case #shorts", "template": "sentence math + grant document card + archive news footage",
  "lines": [
   L("Fifty years. Thirty-five years. Two of the defendants in one two hundred and five million dollar Medicare billing case. Both got clemency.", hook("h_duran", tag="SAME CASE \u00b7 1:10-CR-20767", number="50 AND 35 YEARS", label="DURAN AND NEGRON \u00b7 BOTH GOT CLEMENCY"), show="50 years. 35 years. Two of the defendants in one $205 million Medicare billing case. Both got clemency.", tone="hype"),
   L("Lawrence Duran was sentenced to fifty years. Judith Negron, to thirty-five.", clip("C20"), show="Lawrence Duran: 50 years. Judith Negron: 35 years."),
   L("The Justice Department said the company they co-owned billed Medicare over two hundred and five million dollars.", clip("C20"), show="DOJ: the company billed Medicare over $205 million.", tone="hype"),
   L("In twenty twenty-five, Duran's entire sentence was commuted to time served, with no further fines, restitution, probation, or other conditions.", hook("h_duran", tag="DOJ CLEMENCY RECORD \u00b7 2025", number="TIME SERVED", label="DURAN COMMUTATION \u00b7 NO FURTHER RESTITUTION"), show="2025: Duran's entire sentence commuted to time served, \u201cno further fines, restitution, probation, or other conditions\u201d."),
   L("Negron was pardoned in December twenty twenty-six, after a twenty twenty commutation.", clip("C20"), show="Negron: commuted in 2020, pardoned in December 2026."),
   L("What do you make of these clemency grants?", END),
  ]},
]
for i, s in enumerate(shorts, 1):
    json.dump(s, open(os.path.join(HERE, f"short{i}.json"), "w"), indent=1, ensure_ascii=False)
    print(i, len(s["title"]), s["title"], sum(len(l["say"].split()) for l in s["lines"]), "words")
