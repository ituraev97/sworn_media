import json, os, datetime, textwrap
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
W = os.environ.get("W045", "/home/claude/work/045")
POOL = {c["name"]: c for c in json.load(open("pool.json"))}
SKIP = set(json.load(open("skip.json"))) if os.path.exists("skip.json") else set()
def card(name, head, body, cite, y=540):
    bg = Image.new("RGB", (1080, 1920), (11, 11, 13)); d = ImageDraw.Draw(bg)
    fb = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf", 50)
    fr = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf", 42)
    fs = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf", 28)
    d.rectangle((40, y, 1040, y + 560), fill=(243, 238, 227))
    yy = y + 30
    for ln in textwrap.wrap(head, 40): d.text((80, yy), ln, font=fb, fill=(20, 24, 40)); yy += 62
    yy += 20
    for ln in textwrap.wrap(body, 44): d.text((80, yy), ln, font=fr, fill=(20, 24, 40)); yy += 54
    d.text((80, y + 515), cite, font=fs, fill=(90, 90, 100))
    bg.save(f"img/{name}.jpg", quality=90)
card("h_contract", "U.S. Attorney's Office, N.D. Cal. \u00b7 Dec. 22, 2026",
     "\u201cThao promised to commit the City of Oakland to purchase housing units from the Duongs\u2019 housing company, extend the City\u2019s contract with the Duongs\u2019 recycling company, and appoint city officials selected by the Duongs.\u201d",
     "DOJ press release, Dec. 22, 2026 (re-typeset, verbatim)", 500)
card("h_counts", "U.S. Attorney's Office, N.D. Cal. \u00b7 Dec. 22, 2026",
     "\u201cA federal jury today convicted Mayor Sheng Thao, her longtime romantic partner Andre Jones, and local businessmen David Trung Duong and Andy Hung Duong of bribery and fraud offenses.\u201d",
     "DOJ press release, Dec. 22, 2026 (re-typeset, verbatim)", 560)
def lab(n):
    c = POOL[n]; d = datetime.date.fromisoformat(c["date"]); return f"Source: {c['outlet'].replace(' |','').strip()} \u00b7 video posted {d.strftime('%b')} {d.day}, {d.year}"
def clip(n, frm=3.0): assert n in POOL and n not in SKIP, n; return dict(type="clip", file=f"footage/{n}.mp4", **{"from": frm}, label=lab(n))
def L(say, scene=None, show=None, tone="normal"):
    d = {"say": say, "tone": tone}
    if show: d["show"] = show
    if scene: d["scene"] = scene
    return d
def hook(img, **kw):
    d = dict(type="hook", img=f"img/{img}.jpg", pos="50% 0%", zoom=1.0); d.update(kw); return d
PICK = json.load(open("pick.json")) if os.path.exists("pick.json") else {}
def P(k, default): return PICK.get(k, default)
shorts = [
 {"title": "Oakland May Reevaluate Recycling Contract After Thao Verdict #shorts", "template": "DOJ-excerpt hook + KTVU/KPIX/ABC7 footage",
  "lines": [
   L("The CEO of Oakland's recycling provider was convicted. Now the city may reconsider its contract.", hook("h_contract", tag="DOJ \u00b7 DEC. 22, 2026", number="CONTRACT MAY BE RECONSIDERED", label="OAKLAND \u00b7 RECYCLING CONTRACT \u00b7 AFTER VERDICT"), show="The CEO of Oakland\u2019s recycling provider was convicted. Now the city may reconsider its contract.", tone="hype"),
   L("December twenty-second: a federal jury convicted David Duong and former Mayor Sheng Thao.", clip(P("s1l2", "fXnxSPvDDHg_1")), show="Dec. 22: a federal jury convicted David Duong and former Mayor Sheng Thao."),
   L("The Justice Department says the evidence showed Thao promised to extend the city's contract with the Duongs' recycling company.", clip(P("s1l3", "6ZZxKfaDmnI_1")), show="DOJ: the evidence showed Thao promised to extend the City\u2019s contract with the Duongs\u2019 recycling company."),
   L("DOJ says, in exchange, the Duongs funded a seventy-five-thousand-dollar negative mailer campaign, and paid her partner ninety-five thousand for a no-show housing company job.", clip(P("s1l4", "98GqdCuBP-E_1")), show="DOJ: in exchange, the Duongs funded a $75,000 negative mailer campaign and paid $95,000 to her partner for a no-show job at their housing company.", tone="hype"),
   L("Mayor Lee's office told KTVU city leadership is weighing the verdict and whether to reconsider the contract.", clip(P("s1l5", "yZ7CXQXjRto_1")), show="Mayor Lee\u2019s office told KTVU city leadership, \u201cin consultation with the City Attorneys\u2019 office,\u201d is weighing the verdict and whether to reconsider the contract."),
   L("Should Oakland keep the contract?", dict(type="end", cta="SHOULD OAKLAND KEEP THE CONTRACT?"), show="Sentencing has not been scheduled."),
  ]},
 {"title": "23 of 25 Counts: Jury Convicts All 4 in Oakland Bribery Trial #shorts", "template": "DOJ-excerpt hook + KTVU/KPIX/ABC7 footage",
  "lines": [
   L("Twenty-five counts. The jury convicted on twenty-three.", hook("h_counts", tag="DOJ \u00b7 DEC. 22, 2026", number="23 OF 25 COUNTS", label="OAKLAND BRIBERY TRIAL \u00b7 4 CONVICTED"), show="25 counts. The jury convicted on 23.", tone="hype"),
   L("Former Oakland Mayor Sheng Thao: guilty on all six counts she faced.", clip(P("s2l2", "qNvG4KtLhI4_1")), show="Former Oakland Mayor Sheng Thao: guilty on all 6 counts she faced."),
   L("Andy Duong: guilty on all seven.", clip(P("s2l3", "XviWVflBCmY_1")), show="Andy Duong: guilty on all 7."),
   L("Her partner Andre Jones and David Duong were convicted on five counts each, and acquitted of honest services mail fraud, KTVU reported.", clip(P("s2l4", "rR3a4hp43o8_1")), show="Partner Andre Jones and David Duong: convicted on 5 counts each; acquitted of honest services mail fraud (KTVU).", tone="hype"),
   L("Then all four were allowed to go home. KTVU reported the judge could have remanded them into custody. A post-trial motion is expected in January.", clip(P("s2l5", "9LiAtZPvmnQ_1")), show="All 4 were allowed to go home; KTVU: the judge could have remanded them. Post-trial motion expected in January."),
   L("Should they have been taken into custody right away?", dict(type="end", cta="SHOULD THEY HAVE BEEN TAKEN INTO CUSTODY?"), show="No sentencing date yet."),
  ]},
]
for i, s in enumerate(shorts, 1):
    json.dump(s, open(f"short{i}.json", "w"), indent=1, ensure_ascii=False)
    print(i, len(s["title"]), s["title"], sum(len(l["say"].split()) for l in s["lines"]), "words")
