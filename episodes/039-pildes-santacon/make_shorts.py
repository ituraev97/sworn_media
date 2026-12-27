import json, os, datetime, textwrap
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
W = os.environ.get("W039", "/home/claude/work/039")
SKIP = set(json.load(open(f"{HERE}/skip.json"))) if os.path.exists(f"{HERE}/skip.json") else set()
META = {  # video id -> (outlet, date, group)
 "d_zYcvNXDAc": ("ABC7 New York", "2026-12-22", "PLEA"), "UHeYyT01neo": ("ABC News", "2026-12-22", "PLEA"), "4epzmdiN1q0": ("ABC News", "2026-12-23", "PLEA"),
 "5t6gb-tlWM0": ("ABC7 New York", "2026-12-22", "PLEA"), "B2xoterhf6I": ("CNN", "2026-12-22", "PLEA"), "avyruarZqR8": ("CBS New York", "2026-12-22", "PLEA"),
 "kowbNFReoZ4": ("Oxygen True Crime", "2026-12-23", "PLEA"), "JZDm5YaQosE": ("Good Morning America", "2026-12-23", "PLEA"), "00lYyxxTrFw": ("The National Desk", "2026-12-25", "PLEA"),
 "1PYPtAJg53M": ("ABC News", "2026-04-15", "APRIL"), "wk2FmXESy14": ("ABC7 New York", "2026-04-15", "APRIL"), "KZywjWYKI2A": ("ABC7 New York", "2026-04-16", "APRIL"),
 "8uVhGg1ClIw": ("NBC News", "2026-04-16", "APRIL"), "3m0F2GB6b1Y": ("NBC News", "2026-04-15", "APRIL"), "49WnKx3JtbM": ("CBS New York", "2026-04-16", "APRIL"),
 "6LvfDgTn_t4": ("NewsNation", "2026-04-19", "APRIL"), "Bakn1q9HGqA": ("NTD", "2026-04-18", "APRIL")}
def avail():
    fd = f"{W}/footage"
    return sorted(f[:-4] for f in os.listdir(fd) if f.endswith(".mp4")) if os.path.isdir(fd) else []
AV = [n for n in avail() if n not in SKIP and n.rsplit("_", 1)[0] in META]
if not AV: AV = [f"{v}_{i}" for v in META for i in (1, 2, 3)]  # placeholder before footage arrives
_USED = set()
def pick(grp, w=0):
    names = [n for n in AV if META[n.rsplit("_", 1)[0]][2] == grp and n not in _USED]
    names.sort(key=lambda n: (n.rsplit("_", 1)[1], n)); n = names[w % len(names)]; _USED.add(n); return n
def lab(n):
    o, d, _ = META[n.rsplit("_", 1)[0]]; d = datetime.date.fromisoformat(d); return f"Source: {o} \u00b7 video posted {d.strftime('%b')} {d.day}, {d.year}"
def clip(grp, w=0, frm=1.0): n = pick(grp, w); return dict(type="clip", file=f"footage/{n}.mp4", **{"from": frm}, label=lab(n))
F = "/usr/share/fonts/truetype/dejavu/"
def card(name, head, body, foot, big=False):
    bg = Image.new("RGB", (1080, 1920), (11, 11, 13)); d = ImageDraw.Draw(bg)
    d.rectangle((60, 520, 1020, 1000), fill=(243, 238, 227))
    fh = ImageFont.truetype(F + "DejaVuSans-Bold.ttf", 28); fb = ImageFont.truetype(F + ("DejaVuSerif-Bold.ttf" if big else "DejaVuSerif.ttf"), 40 if big else 40); ff = ImageFont.truetype(F + "DejaVuSans.ttf", 21)
    y = 545; d.text((95, y), head, font=fh, fill=(150, 20, 40)); y += 55
    for ln in body:
        for w in textwrap.wrap(ln, 34 if big else 40): d.text((95, y), w, font=fb, fill=(20, 24, 40)); y += (52 if big else 50)
        y += 8
    fl = textwrap.wrap(foot, 78)
    for k, w in enumerate(fl): d.text((95, 1000 - 14 - 26 * (len(fl) - k)), w, font=ff, fill=(90, 90, 100))
    bg.save(f"{HERE}/img/{name}.jpg", quality=90)
card("h_plea", "U.S. v. STEFAN PILDES \u00b7 S.D.N.Y.", ["Guilty plea, Dec. 22, 2026:", "one count, false individual income tax return.", "Maximum: 3 years.", "Sentencing: March 30, 2027."], "RE-TYPESET FROM THE U.S. ATTORNEY'S OFFICE (SDNY) / IRS-CI RELEASE, DEC. 22, 2026")
card("h_alleg", "U.S. v. STEFAN PILDES \u00b7 S.D.N.Y.", ["Indictment announced Apr. 15, 2026:", "one count of wire fraud.", "Alleged: about $2.7 million raised, 2019\u20132024.", "Pleaded not guilty in April."], "RE-TYPESET FROM THE SDNY / IRS-CI RELEASE, APR. 15, 2026; ABC NEWS, DEC. 22")
card("h_quote", "U.S. ATTORNEY JAMIE McDONALD \u00b7 S.D.N.Y.", ["\u201cFittingly on Christmas week, Pildes is now held accountable for his fraud disguised as a holiday charity.\u201d", "(He pleaded guilty to one count of filing a false tax return.)"], "Verbatim, from the U.S. Attorney's Office (SDNY) / IRS-CI release of Dec. 22, 2026", big=True)
def L(say, scene=None, show=None, tone="normal"):
    d = {"say": say, "tone": tone}
    if show: d["show"] = show
    if scene: d["scene"] = scene
    return d
def hook(img, **kw):
    d = dict(type="hook", img=f"img/{img}.jpg", pos="50% 0%", zoom=1.0); d.update(kw); return d
END = dict(type="end", cta="WHAT'S YOUR VERDICT?")
shorts = [
 {"title": "SantaCon Founder Pleads Guilty to Tax Charge: $790K in Personal Expenses, Feds Say #shorts", "template": "number + plea (release card)",
  "lines": [
   L("At least about seven hundred ninety thousand dollars in personal expenses went unreported as income, prosecutors say.", hook("h_plea", tag="GUILTY PLEA \u00b7 DEC. 22, 2026", number="$790,000+", label="PERSONAL EXPENSES NOT REPORTED AS INCOME \u00b7 PROSECUTORS SAY"), show="At least about $790,000 in personal expenses went unreported as income, prosecutors say.", tone="hype"),
   L("Stefan Pildes pleaded guilty in federal court in New York to filing a false tax return.", clip("PLEA", 0), show="Stefan Pildes pleaded guilty in federal court in New York to filing a false tax return."),
   L("The tax loss to the IRS, the release says, was more than two hundred ten thousand dollars.", clip("PLEA", 1), show="Tax loss to the IRS: more than $210,000, per the U.S. Attorney's release."),
   L("In court he said, as quoted by ABC News, I understood at the time it was wrong to underreport my income.", clip("PLEA", 2), show="In court he said, as quoted by ABC News: \u201cI understood at the time it was wrong to underreport my income.\u201d", tone="calm"),
   L("Maximum, three years in prison. Sentencing, March thirtieth, twenty twenty-seven.", clip("PLEA", 3), show="Maximum: 3 years in prison. Sentencing: March 30, 2027."),
   L("Was a tax plea enough?", END),
  ]},
 {"title": "Indictment: More Than $1.4M of SantaCon Money Went to an Entity Pildes Controlled #shorts", "template": "allegation + footage (April indictment)",
  "lines": [
   L("More than one point four million dollars. The indictment says it went into an account of an entity he controlled.", hook("h_alleg", tag="INDICTMENT \u00b7 APRIL 15, 2026", number="$1.4M+", label="ALLEGED IN THE INDICTMENT"), show="More than $1.4 million. The indictment says it went into an account of an entity he controlled.", tone="hype"),
   L("SantaCon raised about two point seven million dollars from twenty nineteen to twenty twenty-four, prosecutors say.", clip("APRIL", 0), show="SantaCon raised about $2.7 million from 2019 to 2024, prosecutors say."),
   L("Prosecutors cite a three hundred sixty-five thousand dollar lakefront renovation and a hundred thousand dollar investment in a friend's Costa Rica resort.", clip("APRIL", 1), show="Prosecutors cite a $365,000 lakefront renovation and a $100,000 investment in a friend's Costa Rica resort."),
   L("In December he pleaded guilty only to a tax charge. His lawyer says the plea confirms he did not defraud attendees or participating bars.", clip("PLEA", 4), show="In December he pleaded guilty only to a tax charge. His lawyer says the plea confirms he did not defraud attendees or participating bars."),
   L("What do you think?", END),
  ]},
 {"title": "U.S. Attorney on SantaCon Founder's Tax Plea: \"Fraud Disguised as a Holiday Charity\" #shorts", "template": "quote card (U.S. Attorney)",
  "lines": [
   L("Fraud disguised as a holiday charity. That is what Manhattan's top federal prosecutor said.", hook("h_quote", tag="U.S. ATTORNEY \u00b7 DEC. 22, 2026", number="\u201cFRAUD DISGUISED AS A HOLIDAY CHARITY\u201d", label="SAID THE U.S. ATTORNEY \u00b7 THE PLEA WAS TO A TAX COUNT"), show="\u201cFraud disguised as a holiday charity.\u201d That is what Manhattan's top federal prosecutor said.", tone="hype"),
   L("U.S. Attorney Jamie McDonald said it when SantaCon founder Stefan Pildes pleaded guilty to filing a false tax return.", clip("PLEA", 5), show="U.S. Attorney Jamie McDonald said it when SantaCon founder Stefan Pildes pleaded guilty to filing a false tax return."),
   L("The plea was a tax charge. The April indictment charged wire fraud, and he pleaded not guilty to that.", clip("APRIL", 2), show="The plea was a tax charge. The April indictment charged wire fraud, and he pleaded not guilty to that."),
   L("His lawyer says the plea confirms he did not defraud attendees and participating bars.", clip("PLEA", 6), show="His lawyer says the plea confirms he did not defraud attendees and participating bars."),
   L("Who is right?", END),
  ]},
]
for i, s in enumerate(shorts, 1):
    json.dump(s, open(os.path.join(HERE, f"short{i}.json"), "w"), indent=1, ensure_ascii=False)
    print(i, len(s["title"]), s["title"], sum(len(l["say"].split()) for l in s["lines"]), "words")
