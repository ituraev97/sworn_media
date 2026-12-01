import json, os
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__)); HL = json.load(open(os.path.join(HERE, "hl.json")))
CR = "U.S. v. Fritsch, No. 2:17-cr-00520-DSF (C.D. Cal.)"
def hookimg(name, key, extra=0.0):
    """1080x1920 hook image: dark field, the REAL document crop (the highlighted passage + margin) in the lower-middle."""
    img, a, b = HL[key]; im = Image.open(f"{HERE}/img/{img}.jpg").convert("RGB"); w, h = im.size
    y0 = max(0, int((a - 0.03 - extra) * h)); y1 = min(h, int((b + 0.03 + extra) * h)); crop = im.crop((0, y0, w, y1))
    s = 1020 / crop.width; crop = crop.resize((1020, max(1, int(crop.height * s))))
    bg = Image.new("RGB", (1080, 1920), (11, 11, 13)); bg.paste(crop, (30, 760)); bg.save(f"{HERE}/img/{name}.jpg", quality=90)
hookimg("h_door", "door", 0.02); hookimg("h_bond", "bond", 0.02); hookimg("h_months", "months", 0.01); hookimg("h_fled", "fled", 0.0)
def doc(key, kicker, src, pan=None):
    img, a, b = HL[key]; c = (a + b) / 2
    return dict(type="doc", img=f"img/{img}.jpg", pan=pan or [max(0.0, round(c - 0.2, 3)), max(0.0, round(c - 0.14, 3))], hl=[0.0, a, 1.0, round(b - a, 4)], kicker=kicker, src=src)
def clip(n, frm, label): return dict(type="clip", file=f"footage/{n}.mp4", **{"from": frm}, label=label)
def L(say, scene=None, show=None, tone="normal"):
    d = {"say": say, "tone": tone}
    if show: d["show"] = show
    if scene: d["scene"] = scene
    return d
def hook(img, **kw):
    d = dict(type="hook", img=f"img/{img}.jpg", pos="50% 0%", zoom=1.0); d.update(kw); return d
KT = "Source: KTLA 5 · FBI adds Fritsch to Most Wanted Fraudsters list · Sept 4, 2026"
AB = "Source: ABC7 Los Angeles · Malibu man on FBI Most Wanted Fraudsters list · Sept 4, 2026"
EM = "Source: EM News · report on the Fritsch verdict · Apr 5, 2025"
MI = "Source: MILENIO · report on Fritsch and the Malibu mansion · Sept 9, 2026"
ZA = "Source: Benjamín Zamora TV · FBI seeks Fritsch · Sept 8, 2026"
FX = "Source: FOX 17 Nashville · FBI expands Most Wanted Fraudsters list · Sept 2026"
FA = "Source: FBI · Director Patel launches the Most Wanted Fraudsters list · June 4, 2026"
FB = "Source: FBI · first arrest from the Most Wanted Fraudsters list (a different case) · June 10, 2026"
FE = "Source: FBI · sixth capture from the Most Wanted Fraudsters list (a different case) · Sept 14, 2026"
shorts = [
 {"title": "15 Years, and the Defendant Wasn't There #shorts", "template": "number reveal (document hook, footage-led)",
  "lines": [
   L("Fifteen years in prison. And the man being sentenced was not in the courtroom.", hook("h_months", tag="SENTENCED IN ABSENTIA", number="15 YEARS", label="BERNHARD FRITSCH|WIRE FRAUD"), show="15 years in prison. And the man being sentenced was not in the courtroom.", tone="hype"),
   L("Bernhard Fritsch ran a celebrity app. A jury convicted him of wire fraud.", clip("fox17_a", 2.0, FX), show="Bernhard Fritsch ran a celebrity app. A jury convicted him of wire fraud."),
   L("The Justice Department says he drove into Mexico. The FBI says he fled to Munich.", clip("fbi_d", 3.0, FB)),
   L("The judge sentenced him anyway. On the record: the courtroom door is unlocked, and the defendant is not here.", clip("fbi_f", 4.0, FE), tone="hype"),
   L("Now the FBI offers up to one hundred fifty thousand dollars for information leading to his arrest and conviction.", clip("ktla_a", 2.0, KT), show="Now the FBI offers up to $150,000 for information leading to his arrest and conviction."),
   L("Would you turn him in?", dict(type="end", cta="FULL CASE ON THE CHANNEL")),
  ]},
 {"title": "$150K FBI Reward: Malibu CEO Convicted, Then Fled #shorts", "template": "footage-led · reward",
  "lines": [
   L("One hundred fifty thousand dollars. That is the FBI's reward for a convicted Malibu chief executive who fled the country.", hook("h_fled", tag="FBI MOST WANTED FRAUDSTER", number="$150K", label="REWARD|BERNHARD FRITSCH"), show="$150,000. That is the FBI's reward for a convicted Malibu chief executive who fled the country.", tone="hype"),
   L("Bernhard Fritsch was found guilty of wire fraud over a celebrity app. A court ordered him to pay twenty-six point eight million dollars in restitution.", clip("abc7_a", 2.0, AB), show="Bernhard Fritsch was found guilty of wire fraud over a celebrity app. A court ordered him to pay $26.8 million in restitution."),
   L("The FBI says he fled to Los Mochis, Mexico, was detained with false identification, then fled to Munich.", clip("abc7_b", 3.0, AB)),
   L("The FBI says he is believed to be living in or near Munich.", clip("abc7_b", 3.0, AB)),
   L("Germany does not extradite its citizens, prosecutors say. Should it?", dict(type="end", cta="FULL CASE ON THE CHANNEL")),
  ]},
 {"title": "18 Months: Ex-Actress Who Helped Fritsch Flee Sentenced #shorts", "template": "timeline · fresh news",
  "lines": [
   L("Eighteen months in prison. For helping a convicted fraudster run from his own sentence.", hook("h_bond", tag="SENTENCED NOV 30", number="18 MONTHS", label="FORMER ACTRESS|HELPED HIM FLEE"), show="18 months in prison. For helping a convicted fraudster run from his own sentence.", tone="hype"),
   L("The Justice Department says she lied to FBI agents, paid someone hiding him in Mexico, and searched how he could reach Germany.", clip("fbi_c", 3.0, FB)),
   L("At least ten payments, about seventy-five hundred dollars. And a five hundred thirty-four dollar hotel charge in Mexico.", clip("fbi_a", 3.0, FA), show="At least 10 payments, about $7,475. And a $534 hotel charge in Mexico."),
   L("The man she helped, Bernhard Fritsch, was sentenced in absentia to fifteen years. The FBI lists him as wanted.", clip("fbi_e", 2.0, FE)),
   L("Was eighteen months enough?", dict(type="end", cta="FULL CASE ON THE CHANNEL")),
  ]},
 {"title": "\"Ten Thousand a Month\": A CEO's Recorded Pitch #shorts", "template": "quote · documents",
  "lines": [
   L("Ten thousand dollars a month. That is what a startup chief executive said, on a recording, he and his executives each earned.", hook("h_door", tag="RECORDED PITCH · 2017", number="$10K/MO", label="WHAT HE SAID|WHAT PROSECUTORS SAY"), show="$10,000 a month. That is what a startup chief executive said, on a recording, he and his executives each earned.", tone="hype"),
   L("The indictment alleged that Fritsch caused more than seven point nine million dollars of StarClub money to move to accounts he controlled.", clip("fbi_e", 2.0, FE), show="The indictment alleged that Fritsch caused more than $7.9 million of StarClub money to move to accounts he controlled."),
   L("He said StarClub had two million in the bank. The government says it had under five hundred thousand.", clip("fbi_b", 2.0, FB), show="He said StarClub had $2 million in the bank. The government says it had under $500,000."),
   L("A jury convicted him of wire fraud. Then he fled. The FBI put him on its Most Wanted Fraudsters list.", clip("abc7_a", 4.0, AB)),
   L("What would you have asked him?", dict(type="end", cta="FULL CASE ON THE CHANNEL")),
  ]},
]
for i, s in enumerate(shorts, 1):
    json.dump(s, open(os.path.join(HERE, f"short{i}.json"), "w"), indent=1, ensure_ascii=False)
    print(i, len(s["title"]), s["title"], sum(len(l["say"].split()) for l in s["lines"]), "words")
