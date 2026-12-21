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
hookimg("h_sent", "plea_sent", 0.0, 700); hookimg("h_pass", "plea_pass", 0.0, 700)
quotecard("h_mistake", "This was a mistake on my part.", "Docket entry by U.S. District Judge Landya McCafferty, Mar. 24, 2026 \u2014 as quoted by Fox News")
def lab(n):
    c = POOL[n]; d = datetime.date.fromisoformat(c["date"]); return f"Source: {c['outlet']} \u00b7 video posted {d.strftime('%b')} {d.day}, {d.year}"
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
 {"title": "1 Year and a Day for a Hack. Then a Plane Went Missing. #shorts", "template": "number reveal (sentence document, footage-led)",
  "lines": [
   L("One year and a day in prison. That was the sentence for a hack and a fake passport application. Andrew Mahn.", hook("h_sent", tag="SENTENCED \u00b7 WIRE FRAUD + PASSPORT FRAUD", number="1 YEAR + 1 DAY", label="U.S. v. MAHN \u00b7 STIPULATED IN PLEA"), show="1 year and a day in prison. That was the sentence for a hack and a fake passport application. Andrew Mahn.", tone="hype"),
   L("Then, on December thirteenth, a rented plane took off from Laconia, New Hampshire. Police believe the pilot was him.", clip("dFEX6D8tTYM", 1, 3.0), show="Then, on December 13, a rented plane took off from Laconia, New Hampshire. Police believe the pilot was him."),
   L("Four days later, the plane turned up empty at an airport near Montreal, Quebec police said.", clip("uKvl3jdSPEM", 1, 4.0)),
   L("WIRED reports he told it, on a video call, that he is in Moscow. Officials have not confirmed that.", clip("gEJiAF6Au6Y", 1, 3.0)),
   L("Will he ever face a judge again?", END),
  ]},
 {"title": "\"This Was a Mistake on My Part\": The Judge and the Hacker #shorts", "template": "quote-card (judge's docket entry)",
  "lines": [
   L("\u201cThis was a mistake on my part.\u201d A federal judge wrote that on March twenty-fourth.", hook("h_mistake", tag="DOCKET ENTRY \u00b7 MAR. 24, 2026", number="A MISTAKE", label="AS QUOTED BY FOX NEWS"), show="\u201cThis was a mistake on my part.\u201d A federal judge wrote that on March 24.", tone="hype"),
   L("She had granted a convicted hacker's request to end his supervised release early, before prosecutors could respond, Fox News reported.", clip("iLl0m52CxVQ", 1, 3.0)),
   L("Fox reported prosecutors called it a procedural error. She reversed it the next day.", clip("V-gj5bg6gOw", 1, 3.0)),
   L("Almost nine months later, a rented plane went missing from New Hampshire. Police say its pilot is believed to be him.", clip("JZdGiqGIEoc", 1, 3.0)),
   L("Full case on the channel.", END),
  ]},
 {"title": "2022: A Fake-Name Passport. 2026: A Plane Found Empty. #shorts", "template": "document-led trailer (plea agreement)",
  "lines": [
   L("November fifteenth, twenty twenty-two. A man free on release applies for a U.S. passport in a false name, the plea agreement says.", hook("h_pass", tag="PLEA AGREEMENT \u00b7 D.N.H.", number="NOV 15, 2022", label="FALSE-NAME PASSPORT APPLICATION"), show="November 15, 2022. A man free on release applies for a U.S. passport in a false name, the plea agreement says.", tone="hype"),
   L("A month later, he wrote a senator's office that he needed to book international travel to Germany for family reasons.", clip("VjwxRIfrjQo", 1, 3.0)),
   L("Years later, a rented plane from Laconia, New Hampshire, turns up empty in Quebec.", clip("eQzPEa9hKzo", 1, 3.0)),
   L("The man, Andrew Mahn, told WIRED he is in Moscow. Officials have not confirmed it.", clip("0qkXpcs2YM4", 1, 3.0)),
   L("Full case on the channel.", END),
  ]},
]
for i, s in enumerate(shorts, 1):
    json.dump(s, open(os.path.join(HERE, f"short{i}.json"), "w"), indent=1, ensure_ascii=False)
    print(i, len(s["title"]), s["title"], sum(len(l["say"].split()) for l in s["lines"]), "words")
