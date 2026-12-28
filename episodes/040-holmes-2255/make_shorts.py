import json, os, datetime, textwrap
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
W = os.environ.get("W040", "/home/claude/work/040")
SKIP = set(json.load(open(f"{HERE}/skip.json")))
META = {  # video id -> (outlet, date, group)
 "7d6MrYg8BBA": ("ABC News", "2022-01-04", "TRIAL"), "5FEMqAcjl0U": ("ABC News", "2022-01-04", "TRIAL"), "NzlyW504S70": ("ABC News", "2022-01-04", "TRIAL"),
 "cNY7jAjJYIo": ("AP Archive", "2022-01-09", "TRIAL"), "ML_m9MoJ1DU": ("NBC Bay Area", "2021-09-23", "TRIAL"), "8eN9fEiA0CE": ("ABC News", "2021-12-17", "TRIAL"),
 "JOmx08qQM5M": ("ABC News", "2021-08-31", "TRIAL"), "diLpKgk0_JE": ("Yahoo Finance", "2022-11-18", "TRIAL"),
 "qdywfPM7byI": ("AP Archive", "2023-06-04", "PRISON"),
 "rGfaJZAdfNE": ("CNBC", "2015-10-16", "OWN"), "UiNFXcI9Rb8": ("CBS Mornings", "2015-04-16", "OWN"), "VHWxVLP03Fo": ("CNN", "2016-08-02", "OWN"),
 "9KFMcHmUZMY": ("Good Morning America", "2026-12-27", "NOW")}
def avail():
    fd = f"{W}/footage"
    return sorted(f[:-4] for f in os.listdir(fd) if f.endswith(".mp4")) if os.path.isdir(fd) else []
AV = [n for n in avail() if n not in SKIP and n.rsplit("_", 1)[0] in META]
if not AV: AV = [f"{v}_{i}" for v in META for i in (1, 2, 3)]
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
card("h_files", "U.S. v. HOLMES \u00b7 N.D. CAL. \u00b7 DKT. 1819", ["Holmes's \u00a7 2255 motion, Dec. 17, 2026 (defense allegation):", "\u201c\u2026a third party preserved, on a cloud-based file-sharing platform, 17.9 terabytes of data containing more than 28 million files\u2026\u201d"], "RE-TYPESET FROM HOLMES'S MOTION TO VACATE (DKT. 1819, BRIEF P. 1 / ECF P. 8). THESE ARE THE DEFENSE'S CLAIMS, NOT FINDINGS OF THE COURT.")
card("h_untimely", "U.S. v. HOLMES \u00b7 N.D. CAL. \u00b7 DKT. 1826", ["Government filing, Dec. 18, 2026:", "\u201cOn December 17, 2026, the defendant filed an untimely 2255 Motion, which is accompanied by more than 60 exhibits, totaling more than 500 pages.\u201d"], "RE-TYPESET FROM THE UNITED STATES' MOTION FOR EXTENSION OF TIME (DKT. 1826, P. 2).")
def L(say, scene=None, show=None, tone="normal"):
    d = {"say": say, "tone": tone}
    if show: d["show"] = show
    if scene: d["scene"] = scene
    return d
def hook(img, **kw):
    d = dict(type="hook", img=f"img/{img}.jpg", pos="50% 0%", zoom=1.0); d.update(kw); return d
END = dict(type="end", cta="WHAT'S YOUR VERDICT?")
shorts = [
 {"title": "28M+ Files: Holmes Asks Court to Vacate Conviction #shorts", "template": "number + defense motion (card) + news footage",
  "lines": [
   L("Seventeen point nine terabytes. More than twenty-eight million files. Elizabeth Holmes says the jury never saw them.", hook("h_files", tag="\u00a7 2255 MOTION \u00b7 DEC. 17, 2026", number="28 MILLION+ FILES", label="HOLMES'S MOTION SAYS \u00b7 17.9 TERABYTES \u00b7 DEFENSE ALLEGATION"), show="17.9 terabytes. More than 28 million files. Holmes's motion says the jury never saw them.", tone="hype"),
   L("On December seventeenth, her lawyers asked a federal judge to vacate her conviction, or at least hold an evidentiary hearing.", clip("NOW", 0), show="Dec. 17: her lawyers asked a federal judge to vacate her conviction or hold an evidentiary hearing."),
   L("The motion says prosecutors offered testimony about seven failed tests, while Theranos had conducted eight million during the relevant period.", clip("TRIAL", 0), show="The motion says prosecutors offered testimony about 7 failed tests, while Theranos had conducted 8 million during the relevant period.", tone="hype"),
   L("In a December eighteenth request for more time, prosecutors call it untimely.", clip("TRIAL", 1), show="Dec. 18, in a request for more time, prosecutors call it \u201cuntimely.\u201d"),
   L("Status conference: December twenty-ninth.", clip("PRISON", 0), show="Status conference: Dec. 29, San Jose.", tone="calm"),
   L("Should a judge grant her motion?", END),
  ]},
 {"title": "Holmes Motion: Prosecutors Say \u201cUntimely,\u201d Want Until Feb. 19 #shorts", "template": "quote card (government filing) + footage",
  "lines": [
   L("Untimely. That is what prosecutors call Elizabeth Holmes's new motion to vacate her conviction.", hook("h_untimely", tag="GOVERNMENT FILING \u00b7 DEC. 18, 2026", number="\u201cUNTIMELY\u201d", label="PROSECUTORS ON HOLMES'S \u00a7 2255 MOTION"), show="\u201cUntimely.\u201d That is what prosecutors call Holmes's new motion to vacate her conviction.", tone="hype"),
   L("In a December eighteenth filing, they note it comes with more than sixty exhibits, over five hundred pages.", clip("TRIAL", 2), show="Dec. 18 filing: more than 60 exhibits, totaling more than 500 pages."),
   L("Holmes's motion argues it is timely, with a deadline of March twenty-third, twenty twenty-seven.", clip("TRIAL", 3), show="Holmes's motion argues it is timely: deadline March 23, 2027."),
   L("Prosecutors asked for until February nineteenth to respond.", clip("TRIAL", 4), show="Prosecutors asked for until Feb. 19, 2027 to respond.", tone="hype"),
   L("The judge stayed the briefing deadlines until a status conference on December twenty-ninth.", clip("TRIAL", 5), show="The judge stayed the briefing deadlines pending a Dec. 29 status conference.", tone="calm"),
   L("Do you think her motion is timely?", END),
  ]},
]
for i, s in enumerate(shorts, 1):
    json.dump(s, open(os.path.join(HERE, f"short{i}.json"), "w"), indent=1, ensure_ascii=False)
    print(i, len(s["title"]), s["title"], sum(len(l["say"].split()) for l in s["lines"]), "words")
