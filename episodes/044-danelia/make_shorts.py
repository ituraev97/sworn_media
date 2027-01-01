import json, os, datetime
HERE = os.path.dirname(os.path.abspath(__file__))
W = os.environ.get("W044", "/home/claude/work/044")
SKIP = set(json.load(open(f"{HERE}/skip.json"))) if os.path.exists(f"{HERE}/skip.json") else set()
META = {  # video id -> (outlet label, date posted, group)
 "dFtO2fL97gY": ("DOJ press conference", "2025-06-30", "DOJ"), "RzE_DC40D1U": ("HHS-OIG remarks", "2025-06-30", "OIG"),
 "BD1xhy5u3JA": ("CBS New York", "2025-06-30", "CBS"), "5lU3XIXIXs4": ("DEA", "2025-07-03", "DEA")}
PREF = json.load(open(f"{HERE}/pref.json")) if os.path.exists(f"{HERE}/pref.json") else {}
def avail():
    fd = f"{W}/footage"
    return sorted(f[:-4] for f in os.listdir(fd) if f.endswith(".mp4")) if os.path.isdir(fd) else []
AV = [n for n in avail() if n not in SKIP and n.rsplit("_", 1)[0] in META]
if not AV: AV = [f"{v}_{i}" for v in META for i in range(1, 11)]
_USED = set()
def pick(grp, w=0):
    names = [n for n in AV if META[n.rsplit("_", 1)[0]][2] == grp and n not in _USED]
    if not names: names = [n for n in AV if n not in _USED]
    pl = PREF.get(grp, [])
    names.sort(key=lambda n: (pl.index(n) if n in pl else 99, n.rsplit("_", 1)[0], int(n.rsplit("_", 1)[1])))
    n = names[w % len(names)]; _USED.add(n); return n
def lab(n):
    o, d, _ = META[n.rsplit("_", 1)[0]]; d = datetime.date.fromisoformat(d); return "ARCHIVE \u00b7 " + f"Source: {o} \u00b7 {d.strftime('%b')} {d.day}, {d.year}"
def clip(grp, w=0, frm=1.0): n = pick(grp, w); return dict(type="clip", file=f"footage/{n}.mp4", **{"from": frm}, label=lab(n))
def clipn(n, frm=1.0): _USED.add(n); return dict(type="clip", file=f"footage/{n}.mp4", **{"from": frm}, label=lab(n))
def L(say, scene=None, show=None, tone="normal"):
    d = {"say": say, "tone": tone}
    if show: d["show"] = show
    if scene: d["scene"] = scene
    return d
def hook(img, **kw):
    d = dict(type="hook", img=f"img/{img}.jpg", pos="50% 0%", zoom=1.0); d.update(kw); return d
END = dict(type="end", cta="WHAT'S YOUR VERDICT?")
shorts = [
 {"title": "Danelia PLEADS GUILTY: Laundering in Nearly $3B Medicare Scheme #shorts", "template": "DOJ surveillance-photo hook + DOJ/CBS archive footage",
  "lines": [
   L("A man just pleaded guilty to conspiring to launder money from a nearly three billion dollar Medicare claims scheme.", hook("h_plea", tag="DOJ \u00b7 DEC. 28, 2026", number="NEARLY $3B IN CLAIMS", label="GUILTY PLEA \u00b7 MONEY LAUNDERING CONSPIRACY"), show="He pleaded guilty to conspiring to launder money from a scheme that submitted nearly $3 billion in fraudulent Medicare claims.", tone="hype"),
   L("Goga Danelia, thirty-seven, from the country of Georgia.", clip("OIG"), show="Goga Danelia, 37, of the country of Georgia."),
   L("The Justice Department says a criminal organization based in Russia and elsewhere used stolen American identities.", clip("CBS"), show="DOJ: a criminal organization based in Russia and elsewhere used stolen American identities."),
   L("At least twelve and a half million dollars was paid to Centennial Med Supply, a fraudulent equipment company the Justice Department links to him and a co-conspirator.", clip("OIG"), show="At least ~$12.5M paid to Centennial Med Supply, a fraudulent DME company DOJ links to him and a co-conspirator."),
   L("F.B.I. Boston's Ted Docks says he played, quote, an integral role in laundering big money.", clip("CBS"), show="FBI Boston's Ted Docks (DOJ release, Dec. 28, 2026): he \u201cplayed an integral role in laundering big money.\u201d"),
   L("He faces up to twenty years. What should the sentence be?", dict(type="end", cta="WHAT SHOULD THE SENTENCE BE?"), show="Maximum: 20 years. Sentencing date not yet set."),
  ]},
 {"title": "Gold Rush: Medicare Set to Pay $4.45B, All but $41M Stopped #shorts", "template": "DOJ release-heading hook + DOJ/OIG/CBS archive footage",
  "lines": [
   L("Prosecutors allege a ten point six billion dollar Medicare fraud scheme.", hook("h_takedown", tag="DOJ \u00b7 JUN. 30, 2025 \u00b7 ALLEGED", number="$10.6B ALLEGED", label="OPERATION GOLD RUSH \u00b7 MEDICARE \u00b7 ALLEGED"), show="Alleged $10.6B in fraudulent Medicare claims.", tone="hype"),
   L("Medicare was set to pay four point four five billion; all but about forty-one million was stopped.", clipn("BD1xhy5u3JA_6", 0.5), show="Medicare was set to pay ~$4.45B; all but ~$41M was stopped.", tone="hype"),
   L("The scheme, prosecutors alleged in June twenty twenty-five, used stolen identities of over a million Americans.", clipn("BD1xhy5u3JA_7", 3.0), show="The scheme, prosecutors alleged in June 2025, used stolen identities of over a million Americans."),
   L("The Justice Department says Medicare supplemental insurers still paid about nine hundred million.", clipn("5lU3XIXIXs4_2", 2.0), show="DOJ: Medicare supplemental insurers still paid ~$900M.", tone="hype"),
   L("Separately, Goga Danelia pleaded guilty December twenty-eighth to conspiring to launder money in connection with Operation Gold Rush. His case: nearly three billion dollars in claims.", clipn("BD1xhy5u3JA_5", 0.0), show="Dec. 28, 2026: Goga Danelia pleaded guilty to money laundering conspiracy in connection with Operation Gold Rush. His case: nearly $3B in claims, not the figures above.", tone="hype"),
   L("Could you spot a fake claim on your Medicare statement?", dict(type="end", cta="WHAT DO YOU THINK?")),
  ]},
]
for i, s in enumerate(shorts, 1):
    json.dump(s, open(os.path.join(HERE, f"short{i}.json"), "w"), indent=1, ensure_ascii=False)
    print(i, len(s["title"]), s["title"], sum(len(l["say"].split()) for l in s["lines"]), "words")
