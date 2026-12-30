import json, os, datetime
from PIL import Image, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__))
W = os.environ.get("W042", "/home/claude/work/042")
SKIP = set(json.load(open(f"{HERE}/skip.json")))
META = {  # video id -> (outlet, date posted, group)
 "mj6_3KRYXkY": ("USAO S.D. Fla. briefing", "2024-04-16", "BR"),
 "cAuvAView4c": ("CBS Miami", "2023-12-04", "N23"), "gXqJqQ-xDGI": ("10 Tampa Bay News / AP", "2023-12-04", "N23"),
 "mSVdkQgBd5Q": ("10 Tampa Bay News", "2023-12-05", "N23"), "OVV3hF6HO2M": ("New York Post", "2023-12-04", "N23"),
 "6pJM8Vto6wQ": ("Forbes Breaking News", "2023-12-04", "N23"), "qfdXf7LOO70": ("Bloomberg News", "2023-12-04", "N23"),
 "rTBJyeZiKLs": ("The Hill", "2023-12-05", "N23")}
def avail():
    fd = f"{W}/footage"
    return sorted(f[:-4] for f in os.listdir(fd) if f.endswith(".mp4")) if os.path.isdir(fd) else []
AV = [n for n in avail() if n not in SKIP and n.rsplit("_", 1)[0] in META]
if not AV: AV = [f"{v}_{i}" for v in META for i in range(1, 13)]
_USED = set()
PREF = ["OVV3hF6HO2M_3","OVV3hF6HO2M_1","cAuvAView4c_2","OVV3hF6HO2M_2","mj6_3KRYXkY_10","mj6_3KRYXkY_4","mj6_3KRYXkY_5","mj6_3KRYXkY_7"]
def pick(grp, w=0):
    names = [n for n in AV if META[n.rsplit("_", 1)[0]][2] == grp and n not in _USED]
    names.sort(key=lambda n: (PREF.index(n) if n in PREF else 99, int(n.rsplit("_", 1)[1]), n)); n = names[w % len(names)]; _USED.add(n); return n
def lab(n):
    o, d, _ = META[n.rsplit("_", 1)[0]]; d = datetime.date.fromisoformat(d); return "ARCHIVE \u00b7 " + f"Source: {o} \u00b7 {d.strftime('%b')} {d.day}, {d.year}"
def clip(grp, w=0, frm=1.0): n = pick(grp, w); return dict(type="clip", file=f"footage/{n}.mp4", **{"from": frm}, label=lab(n))
def hookimg(src, out, top=335):
    im = Image.open(f"{HERE}/img/{src}").convert("RGB")
    bg = im.resize((1080, 1920)).filter(ImageFilter.GaussianBlur(40))
    im = im.crop((0, 0, im.width, int(im.height * 0.72)))
    w = 1080; h = int(im.height * w / im.width); ph = im.resize((w, h))
    bg.paste(ph, (0, top)); bg.save(f"{HERE}/img/{out}", quality=90)
hookimg("rocha_decades.jpg", "h_decades.jpg"); hookimg("rocha_grand.jpg", "h_grand.jpg")
def L(say, scene=None, show=None, tone="normal"):
    d = {"say": say, "tone": tone}
    if show: d["show"] = show
    if scene: d["scene"] = scene
    return d
def hook(img, **kw):
    d = dict(type="hook", img=f"img/{img}.jpg", pos="50% 0%", zoom=1.0); d.update(kw); return d
END = dict(type="end", cta="WHAT'S YOUR VERDICT?")
shorts = [
 {"title": "Ex-Ambassador Victor Rocha, Cuban Spy, Loses U.S. Citizenship #shorts", "template": "number + FBI undercover still (DOJ affidavit) + briefing/news footage",
  "lines": [
   L("A former U.S. ambassador who admitted spying for Cuba has lost his American citizenship, the Justice Department said.", hook("h_decades", tag="DOJ \u00b7 DEC. 29, 2026", number="15 YEARS PRISON", label="THEN: CITIZENSHIP REVOKED \u00b7 U.S. v. ROCHA, 1:23-CR-20464 \u00b7 FBI IMAGE FROM DOJ AFFIDAVIT"), show="A former U.S. ambassador who admitted spying for Cuba has lost his American citizenship, the Justice Department said.", tone="hype"),
   L("Victor Manuel Rocha was U.S. ambassador to Bolivia, two thousand to two thousand two.", clip("N23"), show="Victor Manuel Rocha was U.S. ambassador to Bolivia, 2000 to 2002."),
   L("In April twenty twenty-four, he admitted he secretly worked for Cuban intelligence, starting around nineteen seventy-three.", clip("BR"), show="April 2024: he admitted he secretly worked for Cuban intelligence, starting around 1973.", tone="hype"),
   L("A judge sentenced him to fifteen years, the maximum.", clip("BR"), show="A judge sentenced him to 15 years, the maximum."),
   L("A federal court in South Florida revoked the citizenship he got in nineteen seventy-eight.", clip("N23"), show="A federal court in South Florida revoked the citizenship he got in 1978.", tone="hype"),
   L("Should a court be able to take citizenship back?", END),
  ]},
 {"title": "Rocha Admitted Spying for Cuba Around 1973. Citizen in 1978. #shorts", "template": "timeline numbers + FBI undercover still (DOJ affidavit) + briefing/news footage",
  "lines": [
   L("Around nineteen seventy-three: spying for Cuba, he admitted. Nineteen seventy-eight: citizen. Two thousand: ambassador.", hook("h_grand", tag="SAME MAN \u00b7 U.S. v. ROCHA", number="c.1973 \u2192 1978 \u2192 2000", label="SPY (HIS ADMISSION) \u00b7 CITIZEN \u00b7 AMBASSADOR"), show="c. 1973: spying for Cuba, he admitted. 1978: citizen. 2000: ambassador.", tone="hype"),
   L("He pleaded guilty in April twenty twenty-four to acting as an illegal Cuban agent.", clip("BR"), show="He pleaded guilty in April 2024 to acting as an illegal Cuban agent."),
   L("Meeting an undercover FBI agent posing as Cuban intelligence, he called the U.S., quote, the enemy, DOJ says.", clip("N23"), show="Meeting an undercover FBI agent posing as Cuban intelligence (2022\u201323), he called the U.S. \u201cthe enemy,\u201d DOJ says."),
   L("He described his work for Cuba as, quote, more than a grand slam.", hook("h_grand", zoom=1.35, tag="DOJ \u00b7 APRIL 12, 2024 RELEASE", number="\u201cGRAND SLAM\u201d", label="ROCHA TO FBI UNDERCOVER \u00b7 IMAGE FROM DOJ AFFIDAVIT"), show="He described his work for Cuba as \u201cmore than a grand slam\u201d.", tone="hype"),
   L("Sentenced to fifteen years. Now a federal court has revoked his citizenship, DOJ said.", clip("N23"), show="Sentenced to 15 years. Now a federal court has revoked his citizenship, DOJ said.", tone="hype"),
   L("Was fifteen years enough?", END),
  ]},
]
for i, s in enumerate(shorts, 1):
    json.dump(s, open(os.path.join(HERE, f"short{i}.json"), "w"), indent=1, ensure_ascii=False)
    print(i, len(s["title"]), s["title"], sum(len(l["say"].split()) for l in s["lines"]), "words")
