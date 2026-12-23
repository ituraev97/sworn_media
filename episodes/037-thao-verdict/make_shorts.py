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
hookimg("h_jail", "ind_jail", 0.0, 700); hookimg("h_over", "v_b", 0.0, 700); hookimg("h_deal", "ind_dealis", 0.0, 700)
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
 {"title": "\"$100 Million Dollars Richer\": Text in Ex-Mayor's Indictment #shorts", "template": "document-led (indictment text)",
  "lines": [
   L("\u201cSo we may go to jail. But we are one hundred million dollars richer.\u201d A text quoted in the indictment of Oakland's former mayor, Sheng Thao.", hook("h_jail", tag="INDICTMENT \u00b7 PARAGRAPH 25", number="$100 MILLION", label="TEXT QUOTED BY PROSECUTORS"), show="\u201cSo we may go to jail... But we are $100 million dollars richer.\u201d A text quoted in the indictment of Oakland's former mayor, Sheng Thao.", tone="hype"),
   L("Ten days after the election, the indictment says, a businessman sent it to Andy Duong.", clip("INDICT", 0, 3.0)),
   L("Duong replied, the indictment says: \u201cMoney buys everything.\u201d", clip("INDICT", 0, 3.0)),
   L("On December twenty-second, a federal jury convicted Thao on all six counts. Andy Duong was convicted on all seven.", clip("VERDICT", 0, 3.0), show="On December 22, a federal jury convicted Thao on all 6 counts. Andy Duong was convicted on all 7."),
   L("Full case on the channel.", END),
  ]},
 {"title": "Oakland's Ex-Mayor Sheng Thao: Guilty on 6 of 6 Counts #shorts", "template": "number reveal (DOJ verdict release, trailer)",
  "lines": [
   L("Six counts. Six guilty verdicts. Oakland's former mayor, Sheng Thao.", hook("h_over", tag="GUILTY \u00b7 DEC. 22, 2026", number="6 OF 6", label="U.S. v. THAO \u00b7 N.D. CAL."), show="6 counts. 6 guilty verdicts. Oakland's former mayor, Sheng Thao.", tone="hype"),
   L("The Justice Department says the evidence showed she promised official help in exchange for a seventy-five-thousand-dollar negative mailer campaign, and ninety-five thousand dollars in payments to her partner for a no-show job.", clip("VERDICT", 14, 0.0), show="The Justice Department says the evidence showed she promised official help in exchange for a $75,000 negative mailer campaign, and $95,000 in payments to her partner for a no-show job."),
   L("The maximums on her six counts add up to ninety-five years, KTVU reported. The sentence has not been set.", clip("VERDICT", 20, 0.0), show="The maximums on her 6 counts add up to 95 years, KTVU reported. The sentence has not been set."),
   L("Full story on the channel.", END),
  ]},
 {"title": "\"The Deal Is the Deal\": Quoted in Oakland Indictment #shorts", "template": "quote-led (indictment paragraph 49)",
  "lines": [
   L("\u201cThe deal is the deal.\u201d That is what the indictment says David Duong said at a recorded meeting, on November twenty-eighth, twenty twenty-three.", hook("h_deal", tag="INDICTMENT \u00b7 PARAGRAPH 49", number="\"THE DEAL IS THE DEAL\"", label="RECORDED BOARD MEETING"), show="\u201cThe deal is the deal.\u201d That is what the indictment says David Duong said at a recorded meeting, on November 28, 2023.", tone="hype"),
   L("The indictment describes the deal as official help from Oakland's mayor in exchange for payments to her partner and a negative mailer campaign.", clip("INDICT", 0, 3.0)),
   L("Federal agents raided in June twenty twenty-four. On December twenty-second, a jury convicted all four defendants.", clip("RAID", 0, 3.0), show="Federal agents raided in June 2024. On December 22, a jury convicted all 4 defendants."),
   L("Was the verdict the right call? Tell us in the comments.", END),
  ]},
]
shorts[1]["lines"][1]["cuts"] = [{"at": 0.5, "scene": clip("VERDICT", 26, 0.0)}]
for i, s in enumerate(shorts, 1):
    json.dump(s, open(os.path.join(HERE, f"short{i}.json"), "w"), indent=1, ensure_ascii=False)
    print(i, len(s["title"]), s["title"], sum(len(l["say"].split()) for l in s["lines"]), "words")
