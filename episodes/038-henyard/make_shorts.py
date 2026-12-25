import json, os, datetime, textwrap
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); HL = json.load(open(os.path.join(HERE, "hl.json"))); POOL = {c["name"]: c for f in ("a","b","c","d") for c in json.load(open(os.path.join(HERE, f"footage_pool_{f}.json")))}
SKIP = set(json.load(open(os.path.join(HERE, "skip.json")))) if os.path.exists(os.path.join(HERE, "skip.json")) else set()
def hookimg(name, key, extra=0.0, y=720):
    img, a, b = HL[key]
    im = Image.open(f"{HERE}/img/{img}.jpg").convert("RGB"); w, h = im.size
    y0 = max(0, int((a - 0.01 - extra) * h)); y1 = min(h, int((b + 0.01 + extra) * h)); crop = im.crop((0, y0, w, y1))
    s = 1020 / crop.width; crop = crop.resize((1020, max(1, int(crop.height * s))))
    bg = Image.new("RGB", (1080, 1920), (11, 11, 13)); bg.paste(crop, (30, y)); bg.save(f"{HERE}/img/{name}.jpg", quality=90)
def quotecard(name, text, cite):
    bg = Image.new("RGB", (1080, 1920), (11, 11, 13)); d = ImageDraw.Draw(bg)
    f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf", 78); fs = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf", 38)
    y = 760
    d.rectangle((60, 700, 1020, 1340), fill=(243, 238, 227))
    for ln in textwrap.wrap("\u201c" + text + "\u201d", 20): d.text((110, y - 30), ln, font=f, fill=(20, 24, 40)); y += 100
    y += 40
    for ln in textwrap.wrap(cite, 44): d.text((110, y - 30), ln, font=fs, fill=(90, 90, 100)); y += 50
    bg.save(f"{HERE}/img/{name}.jpg", quality=90)
hookimg("h_glam", "i_glam", 0.0, 700); hookimg("h_rel", "r_t", 0.0, 700); hookimg("h_vegas", "i_tix", 0.0, 700); hookimg("h_car", "i_vehicle", 0.0, 700)
def lab(n):
    c = POOL[n]; d = datetime.date.fromisoformat(c["date"]); return f"Source: {c['outlet']} \u00b7 video posted {d.strftime('%b')} {d.day}, {d.year}"
_USED = set()
def pick(grp, w=0):
    names = sorted([n for n, c in POOL.items() if c["grp"] == grp and n not in SKIP and n not in _USED], key=lambda n: (int(n.rsplit("_", 1)[1]), n))
    n = names[w]; _USED.add(n); return n
def clip(grp, w=0, frm=3.0): n = pick(grp, w); return dict(type="clip", file=f"footage/{n}.mp4", **{"from": frm}, label=lab(n))
def L(say, scene=None, show=None, tone="normal"):
    d = {"say": say, "tone": tone}
    if show: d["show"] = show
    if scene: d["scene"] = scene
    return d
def hook(img, **kw):
    d = dict(type="hook", img=f"img/{img}.jpg", pos="50% 0%", zoom=1.0); d.update(kw); return d
END = dict(type="end", cta="FULL CASE ON THE CHANNEL")
shorts = [
 {"title": "$8,822 \"Glam Squad\" Paid by Township, Indictment Says #shorts", "template": "document-led (indictment paragraph 33)",
  "lines": [
   L("Eight thousand eight hundred twenty-two dollars. That is what the indictment says a mayor's Glam Squad cost a township.", hook("h_glam", tag="INDICTMENT \u00b7 PARAGRAPH 33", number="$8,822", label="THORNTON TOWNSHIP FUNDS \u00b7 ALLEGED"), show="$8,822. That is what the indictment says a mayor's Glam Squad cost a township.", tone="hype"),
   L("Tiffany Henyard, former mayor of Dolton, Illinois, is charged with theft of government funds. She is presumed innocent.", clip("ARREST", 0, 3.0)),
   L("The indictment says the township paid three people for her hair, makeup, and wardrobe, and that they were told to invoice for, quote, professional services.", clip("MAYOR", 0, 3.0)),
   L("It says her hairstylist was then hired as an administrative assistant, and did no work other than styling her hair. Prosecutors allege.", clip("MAYOR", 1, 3.0)),
   L("Full case on the channel.", END),
  ]},
 {"title": "Henyard Indicted: 11 Counts, a \"Glam Squad,\" a Vegas Trip #shorts", "template": "number reveal (DOJ release, trailer)",
  "lines": [
   L("Eleven counts. A former Illinois mayor, arrested in Atlanta.", hook("h_rel", tag="INDICTMENT UNSEALED \u00b7 DEC. 15, 2026", number="11 COUNTS", label="U.S. v. HENYARD \u00b7 N.D. ILL."), show="11 counts. A former Illinois mayor, arrested in Atlanta.", tone="hype"),
   L("Tiffany Henyard, the former mayor of Dolton, is charged with conspiracy and theft of government funds. The indictment alleges public money went to trips to Las Vegas, Portland, and New York. A Glam Squad. Car payments. And a ten-thousand-dollar donation to her foundation.", clip("ARREST", 2, 0.0), show="Tiffany Henyard, the former mayor of Dolton, is charged with conspiracy and theft of government funds. The indictment alleges public money went to trips to Las Vegas, Portland, and New York. A Glam Squad. Car payments. And a $10,000 donation to her foundation."),
   L("The maximums on paper add up to one hundred five years. Any sentence would be set by a judge. She is presumed innocent. Next court date, Chicago, January fifth.", clip("ARREST", 3, 0.0), show="The maximums on paper add up to 105 years. Any sentence would be set by a judge. She is presumed innocent. Next court date, Chicago, January 5."),
   L("Full story on the channel.", END),
  ]},
 {"title": "Indictment: $1,205 in Show Tickets on a Dolton Card #shorts", "template": "document-led (indictment paragraph 14)",
  "lines": [
   L("One thousand two hundred five dollars. For Jabbawockeez tickets, on a village credit card, the indictment says.", hook("h_vegas", tag="INDICTMENT \u00b7 PARAGRAPHS 14, 41(c)", number="$1,205", label="DOLTON CREDIT CARD \u00b7 ALLEGED"), show="$1,205. For Jabbawockeez tickets, on a village credit card, the indictment says.", tone="hype"),
   L("It says former Dolton mayor Tiffany Henyard had her assistant buy ten tickets to a dance show in Las Vegas in May twenty twenty-three. The next day, about nine tickets to a magic show.", clip("ARREST", 4, 3.0), show="It says former Dolton mayor Tiffany Henyard had her assistant buy 10 tickets to a dance show in Las Vegas in May 2023. The next day, about 9 tickets to a magic show."),
   L("She was there for a shopping center conference. The indictment says it served no legitimate purpose for Thornton Township. Those are allegations. She is presumed innocent.", clip("ARREST", 5, 3.0)),
   L("What do you think a jury should hear? Tell us in the comments.", END),
  ]},
 {"title": "Township Car AND Car Checks? $40,891, Indictment Says #shorts", "template": "document-led (indictment paragraph 31)",
  "lines": [
   L("Forty thousand eight hundred ninety-one dollars, for car expenses she never had. That is what the indictment says.", hook("h_car", tag="INDICTMENT \u00b7 PARAGRAPH 31", number="$40,891", label="VEHICLE PAYMENTS \u00b7 ALLEGED"), show="$40,891, for car expenses she never had. That is what the indictment says.", tone="hype"),
   L("Thornton Township bought two SUVs for former supervisor Tiffany Henyard, the indictment says. And paid her about eleven hundred dollars a month for vehicle expenses she never incurred.", clip("MAYOR", 2, 3.0), show="Thornton Township bought two SUVs for former supervisor Tiffany Henyard, the indictment says. And paid her about $1,100 a month for vehicle expenses she never incurred."),
   L("The indictment says township policy allowed a township car or a stipend, not both. Three theft counts cover the payments from twenty twenty-two through twenty twenty-four. She is presumed innocent.", clip("MAYOR", 3, 3.0), show="The indictment says township policy allowed a township car or a stipend, not both. Three theft counts cover the payments from 2022 through 2024. She is presumed innocent."),
   L("Full case on the channel.", END),
  ]},
]
for _s in shorts:
    for _l in _s['lines']:
        if 'show' in _l:
            for _a, _b in (('Jabbawockeez', 'Jabba-wokeez'), ('Boutros', 'Boo-tros')): _l['say'] = _l['say'].replace(_a, _b)
for i, s in enumerate(shorts, 1):
    json.dump(s, open(os.path.join(HERE, f"short{i}.json"), "w"), indent=1, ensure_ascii=False)
    print(i, len(s["title"]), s["title"], sum(len(l["say"].split()) for l in s["lines"]), "words")
