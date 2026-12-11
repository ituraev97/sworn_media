import json, os
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); HL = json.load(open(os.path.join(HERE, "hl.json"))); POOL = {c["name"]: c for c in json.load(open(os.path.join(HERE, "footage_pool.json")))}
def hookimg(name, key, extra=0.0, y=720):
    img, a, b = HL[key]; im = Image.open(f"{HERE}/img/{img}.jpg").convert("RGB"); w, h = im.size
    y0 = max(0, int((a - 0.01 - extra) * h)); y1 = min(h, int((b + 0.01 + extra) * h)); crop = im.crop((0, y0, w, y1))
    s = 1020 / crop.width; crop = crop.resize((1020, max(1, int(crop.height * s))))
    bg = Image.new("RGB", (1080, 1920), (11, 11, 13)); bg.paste(crop, (30, y)); bg.save(f"{HERE}/img/{name}.jpg", quality=90)
hookimg("h_sent", "sent", 0.0, 760); hookimg("h_flow", "flow", 0.0, 700); hookimg("h_backdate", "backdate", 0.02, 780); hookimg("h_chanel", "chanel", 0.0, 780)
import datetime
def lab(n):
    c = POOL[n]; d = datetime.date.fromisoformat(c["date"]); return f"Source: {c['outlet']} · video posted {d.strftime('%b')} {d.day}, {d.year}"
def clip(n, frm): return dict(type="clip", file=f"footage/{n}.mp4", **{"from": frm}, label=lab(n))
def L(say, scene=None, show=None, tone="normal"):
    d = {"say": say, "tone": tone}
    if show: d["show"] = show
    if scene: d["scene"] = scene
    return d
def hook(img, **kw):
    d = dict(type="hook", img=f"img/{img}.jpg", pos="50% 0%", zoom=1.0); d.update(kw); return d
END = dict(type="end", cta="FULL CASE ON THE CHANNEL")
# clip names: <id with - -> x, _ -> y>_<window>; sentencing day = u5BEGd0e3Zk, ufzBm7xI9c, iqy7SHjo... see footage_pool.json
S = lambda vid, w=1: f"{vid.replace('-', 'x').replace('_', 'y')}_{w}"
shorts = [
 {"title": "37 Months Asked, 24 Given: Newsom's Ex-Chief of Staff #shorts", "template": "number reveal (sentence, footage-led)",
  "lines": [
   L("Dana Williamson, a former chief of staff to Governor Newsom, just got twenty-four months in federal prison.", hook("h_sent", tag="SENTENCED · DEC 10, 2026", number="24 MONTHS", label="PROSECUTORS ASKED FOR 37"), show="Dana Williamson, a former chief of staff to Governor Newsom, just got 24 months in federal prison.", tone="hype"),
   L("Prosecutors had asked for thirty-seven months, CalMatters reported.", clip(S("u5BEGd0e3Zk"), 4.0), show="Prosecutors had asked for 37 months, CalMatters reported."),
   L("She pleaded guilty to conspiring to take two hundred twenty-five thousand dollars from a dormant campaign account.", clip(S("lfjkMYtx8xA"), 5.0), show="She pleaded guilty to conspiring to take $225,000 from a dormant campaign account."),
   L("Plus a false tax return, and lying to the F-B-I.", clip(S("iq_qOg7SHjo"), 3.0), show="Plus a false tax return, and lying to the FBI."),
   L("The judge also ordered seven hundred twenty-nine thousand, five hundred twenty-three dollars in restitution.", clip(S("ufzBm7-xI9c"), 6.0), show="The judge also ordered $729,523 in restitution."),
   L("Thirty-seven months asked. Twenty-four given. Was it enough?", END, show="37 months asked. 24 given. Was it enough?"),
  ]},
 {"title": "$225,000 Out of a Dormant Campaign Account: The Chart #shorts", "template": "document-led · indictment chart",
  "lines": [
   L("This indictment chart shows how two hundred twenty-five thousand dollars left a dormant campaign account.", hook("h_flow", tag="INDICTMENT · PARAGRAPH 19", number="$225,000", label="THE FLOW OF THE MONEY"), show="This chart from a federal indictment shows how $225,000 left a dormant campaign account.", tone="hype"),
   L("Per the indictment, it went through Williamson's company, then Greg Campbell's, then a payroll provider.", clip(S("jlR8_eFg7Aw"), 4.0)),
   L("It ended in Sean McCluskie's bank account.", clip(S("3j1YBA82Bp8"), 3.0)),
   L("Disguised as pay to his wife, for work prosecutors say she never did.", clip(S("0AcAMlWgMbE"), 3.0)),
   L("All three pleaded guilty. Williamson was sentenced to twenty-four months.", clip(S("vz_f4rWGV3Q"), 3.0), show="All three pleaded guilty. Williamson was sentenced to 24 months."),
   L("Would you have caught it?", END),
  ]},
 {"title": "\"I Need 3 (2019, 2020, 2021)\": The Backdated Contracts #shorts", "template": "document-led · indictment text message",
  "lines": [
   L("July thirtieth, twenty twenty-four. A text. Quote, I need three. Twenty nineteen, twenty twenty, twenty twenty-one.", hook("h_backdate", tag="INDICTMENT · COUNT 19", number="“I NEED 3”", label="2019 · 2020 · 2021"), show="July 30, 2024. A text message. \"I need 3 (2019, 2020, 2021).\"", tone="hype"),
   L("The indictment says Dana Williamson sent it to lobbyist Greg Campbell.", clip(S("Doq-pUmnLdE"), 4.0)),
   L("Prosecutors say the goal was to look eligible for pandemic relief loans.", clip(S("uPE9okA9H7I"), 5.0)),
   L("Campbell answered, On it. The indictment says the contracts were backdated.", clip(S("WNCWjTdZEbI"), 6.0)),
   L("Later she lied to the F-B-I about it, and pleaded guilty to false statements. She got twenty-four months.", clip(S("lLArbUloqmw"), 8.0), show="Later she lied to the FBI about it, and pleaded guilty to false statements. She got 24 months."),
   L("Should backdated paper count as a crime?", END),
  ]},
 {"title": "A Chanel Handbag, a Private Jet: The Williamson Tax Counts #shorts", "template": "trailer · document list",
  "lines": [
   L("The indictment lists a Chanel handbag and ring. A private jet charter. A luxury hotel stay.", hook("h_chanel", tag="INDICTMENT · COUNT 20", number="$160,201", label="ALLEGED PERSONAL SPENDING, DEDUCTED AS BUSINESS"), tone="hype"),
   L("The indictment says Dana Williamson's company deducted them as business expenses in twenty twenty-one.", clip(S("m0p6QyCu3Ik"), 12.0), show="The indictment says Dana Williamson's company deducted them as business expenses in 2021."),
   L("Over three tax years, the Justice Department says, the false deductions added up to about one point seven million dollars.", clip(S("O_7duJIO4bw"), 4.0), show="Over 3 tax years, the Justice Department says, the false deductions added up to about $1.7 million."),
   L("She pleaded guilty to a false tax return for twenty twenty-three, and was sentenced to twenty-four months.", clip(S("CrNmMqOTQl4"), 10.0), show="She pleaded guilty to a false tax return for 2023, and was sentenced to 24 months."),
   L("Full story on the channel.", END),
  ]},
]
for i, s in enumerate(shorts, 1):
    json.dump(s, open(os.path.join(HERE, f"short{i}.json"), "w"), indent=1, ensure_ascii=False)
    print(i, len(s["title"]), s["title"], sum(len(l["say"].split()) for l in s["lines"]), "words")
