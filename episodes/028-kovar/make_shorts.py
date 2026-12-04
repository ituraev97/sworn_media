import json, os
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); HL = json.load(open(os.path.join(HERE, "hl.json")))
def hookimg(name, key, extra=0.0):
    img, a, b = HL[key]; im = Image.open(f"{HERE}/img/{img}.jpg").convert("RGB"); w, h = im.size
    y0 = max(0, int((a - 0.03 - extra) * h)); y1 = min(h, int((b + 0.03 + extra) * h)); crop = im.crop((0, y0, w, y1))
    s = 1020 / crop.width; crop = crop.resize((1020, max(1, int(crop.height * s))))
    bg = Image.new("RGB", (1080, 1920), (11, 11, 13)); bg.paste(crop, (30, 760)); bg.save(f"{HERE}/img/{name}.jpg", quality=90)
hookimg("h_lead", "lead", 0.0); hookimg("h_noinv", "noinv", 0.02); hookimg("h_photob", "ph_b", 0.0); hookimg("h_trial", "trial", 0.01)
def clip(n, frm, label): return dict(type="clip", file=f"footage/{n}.mp4", **{"from": frm}, label=label)
def L(say, scene=None, show=None, tone="normal"):
    d = {"say": say, "tone": tone}
    if show: d["show"] = show
    if scene: d["scene"] = scene
    return d
def hook(img, **kw):
    d = dict(type="hook", img=f"img/{img}.jpg", pos="50% 0%", zoom=1.0); d.update(kw); return d
PC = "Source: U.S. Attorneys (DOJ) video · the Kovar sentence · posted Dec 1, 2026"
N3 = "Source: News 3 Las Vegas · report on the Kovar sentence · Dec 1, 2026"
N8 = "Source: 8 News Now Las Vegas · report on the Kovar sentence · Nov 30, 2026"
shorts = [
 {"title": "$24M AI Supercomputer Pitch: Kovar Gets 12 Years #shorts", "template": "number reveal (release hook, footage-led)",
  "lines": [
   L("Twenty-four million dollars from at least four hundred investors. Prosecutors say it was pitched as an A-I supercomputer that mined crypto.", hook("h_lead", tag="SENTENCED NOV 30", number="$24M", label="BRENT KOVAR|PROFIT CONNECT"), show="$24 million from at least 400 investors. Prosecutors say it was pitched as an AI supercomputer that mined crypto.", tone="hype"),
   L("Brent Kovar's Las Vegas company, Profit Connect, promised fixed returns of fifteen to thirty percent a year, prosecutors say.", clip("pc_02", 4.0, PC), show="Brent Kovar's Las Vegas company, Profit Connect, promised fixed returns of 15 to 30 percent a year, prosecutors say."),
   L("And a one hundred percent money-back guarantee, the Justice Department says.", clip("pc_03", 6.0, PC), show="And a 100% money-back guarantee, the Justice Department says."),
   L("A jury convicted him on fifteen counts. On November thirtieth, a judge gave him one hundred forty-four months.", clip("n3_01", 4.0, N3), show="A jury convicted him on 15 counts. On November 30, a judge gave him 144 months.", tone="hype"),
   L("Would you have trusted a guarantee like that?", dict(type="end", cta="FULL CASE ON THE CHANNEL")),
  ]},
 {"title": "262 Months Asked, 144 Given: Brent Kovar's Sentence #shorts", "template": "sentence math (footage-led)",
  "lines": [
   L("Prosecutors asked for two hundred sixty-two months. The judge gave Brent Kovar one hundred forty-four.", hook("h_trial", tag="SENTENCED NOV 30", number="262 vs 144", label="MONTHS ASKED|MONTHS GIVEN"), show="Prosecutors asked for 262 months. The judge gave Brent Kovar 144.", tone="hype"),
   L("That is nearly twenty-two years asked, and twelve years ordered, plus three years of supervised release.", clip("n3_02", 3.0, N3), show="That is nearly 22 years asked, and 12 years ordered, plus three years of supervised release."),
   L("News 3 Las Vegas reported that his defense had asked for probation.", clip("n3_03", 4.0, N3)),
   L("A jury convicted Kovar on fifteen counts, over a company that told investors it ran an A-I supercomputer.", clip("pc_04", 6.0, PC), show="A jury convicted Kovar on 15 counts, over a company that told investors it ran an AI supercomputer.", tone="hype"),
   L("Was twelve years enough?", dict(type="end", cta="FULL CASE ON THE CHANNEL")),
  ]},
 {"title": "Profit Connect: 'No Transactions Consistent With Investing' #shorts", "template": "document-led · 2021 court order",
  "lines": [
   L("Did not identify any transactions consistent with investing activities. That is what an S-E-C accountant told a federal court in twenty twenty-one.", hook("h_noinv", tag="COURT ORDER · 2021", number="NONE FOUND", label="INVESTING TRANSACTIONS|PER SEC ACCOUNTANT"), show="Did not identify any transactions consistent with investing activities. That is what an SEC accountant told a federal court in 2021.", tone="hype"),
   L("Investors were told their money bought supercomputer time, the order says.", clip("pc_05", 6.0, PC)),
   L("The judge's order says over thirteen million dollars was deposited in its main account.", clip("n3_03", 3.0, N3), show="The judge's order says over $13 million was deposited in its main account."),
   L("It says only six hundred twenty-nine thousand, seven hundred twenty-nine dollars appeared to reach investors. That was the S-E-C's evidence. A jury later convicted Kovar.", clip("pc_06", 6.0, PC), show="It says only $629,729 appeared to reach investors. That order described the SEC's evidence. A jury later convicted Kovar.", tone="hype"),
   L("Would you check a company's bank records first?", dict(type="end", cta="FULL CASE ON THE CHANNEL")),
  ]},
 {"title": "Dune Buggies and \"Supercomputers\": DOJ Data Center Photos #shorts", "template": "photo-led · trailer",
  "lines": [
   L("Dune buggies at the front. A row of alleged tube supercomputers at the back. That is how the Justice Department labels one of its photos.", hook("h_photob", tag="DOJ PHOTOS", number="12 YEARS", label="PROFIT CONNECT|DATA CENTER"), show="Dune buggies at the front. A row of alleged tube supercomputers at the back. That is how the Justice Department labels one of its photos.", tone="hype"),
   L("The photos are from the case against Brent Kovar of Las Vegas. His company, Profit Connect, said it ran an A-I supercomputer.", clip("pc_07", 6.0, PC), show="The photos are from the case against Brent Kovar of Las Vegas. His company, Profit Connect, said it ran an AI supercomputer."),
   L("A jury heard the trial evidence and convicted him on fifteen counts. The judge ordered one hundred forty-four months.", clip("pc_08", 6.0, PC), show="A jury heard the trial evidence and convicted him on 15 counts. The judge ordered 144 months.", tone="hype"),
   L("Full story on the channel.", dict(type="end", cta="FULL CASE ON THE CHANNEL")),
  ]},
]
for i, s in enumerate(shorts, 1):
    json.dump(s, open(os.path.join(HERE, f"short{i}.json"), "w"), indent=1, ensure_ascii=False)
    print(i, len(s["title"]), s["title"], sum(len(l["say"].split()) for l in s["lines"]), "words")
