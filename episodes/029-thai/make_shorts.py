import json, os
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); HL = json.load(open(os.path.join(HERE, "hl.json")))
def hookphoto(name):
    p = Image.open("/home/claude/work/029/src/thai_doj.jpg").convert("RGB"); s = 1020 / p.width; p = p.resize((1020, int(p.height * s)))
    bg = Image.new("RGB", (1080, 1920), (11, 11, 13)); bg.paste(p, (30, 560)); bg.save(f"{HERE}/img/{name}.jpg", quality=90)
def hookimg(name, key, extra=0.0):
    img, a, b = HL[key]; im = Image.open(f"{HERE}/img/{img}.jpg").convert("RGB"); w, h = im.size
    y0 = max(0, int((a - 0.03 - extra) * h)); y1 = min(h, int((b + 0.03 + extra) * h)); crop = im.crop((0, y0, w, y1))
    s = 1020 / crop.width; crop = crop.resize((1020, max(1, int(crop.height * s))))
    bg = Image.new("RGB", (1080, 1920), (11, 11, 13)); bg.paste(crop, (30, 760)); bg.save(f"{HERE}/img/{name}.jpg", quality=90)
hookimg("h_haha", "haha", 0.012); hookimg("h_bank", "banks", 0.0); hookimg("h_dogs", "vn", 0.01); hookphoto("h_photo")
def clip(n, frm, label): return dict(type="clip", file=f"footage/{n}.mp4", **{"from": frm}, label=label)
def L(say, scene=None, show=None, tone="normal"):
    d = {"say": say, "tone": tone}
    if show: d["show"] = show
    if scene: d["scene"] = scene
    return d
def hook(img, **kw):
    d = dict(type="hook", img=f"img/{img}.jpg", pos="50% 0%", zoom=1.0); d.update(kw); return d
KH = "Source: KHOU 11 Houston · video posted Jun 2026"
FB = "ILLUSTRATIVE · FBI video: Most Wanted Fraudsters program (other case) · posted Jun 10, 2026"
FS = "Source: FBI (official video) · Director announces capture of Emylee Thai in Vietnam · posted Sep 14, 2026"
KV = "Source: KVUE Austin · video posted Jun 2026"
VN = "ILLUSTRATIVE · Báo Sức khỏe & Đời sống (Vietnam) · video posted Dec 5, 2026"
KD = "Source: KHOU 11 Houston · video posted Dec 4, 2026"
END = dict(type="end", cta="FULL CASE ON THE CHANNEL")
shorts = [
 {"title": "Emylee Thai, Charged in $142M Case, Back in Houston #shorts", "template": "number reveal (DOJ photo hook, footage-led)",
  "lines": [
   L("One hundred forty-two million dollars billed to Medicare, prosecutors say. And the woman charged allegedly cut off her ankle monitor.", hook("h_photo", tag="ON THE FBI'S MOST WANTED FRAUDSTERS LIST", number="$142M", label="EMYLEE THAI|CHARGED, NOT CONVICTED"), show="$142 million billed to Medicare, prosecutors say. And the woman charged allegedly cut off her ankle monitor.", tone="hype"),
   L("The Justice Department alleges Emylee Thai fled on a private plane to Vietnam, using a false identity.", clip("khou_jun25_a", 4.0, KH)),
   L("The F-B-I put her on its Most Wanted Fraudsters list, with a reward of up to one hundred fifty thousand dollars.", clip("kvue_reward_a", 3.0, KV), show="The FBI put her on its Most Wanted Fraudsters list, with a reward of up to $150,000."),
   L("On December fourth, she was returned to Houston. She is charged, not convicted.", clip("khou_dec4", 3.0, KD), show="On December 4, she was returned to Houston. She is charged, not convicted.", tone="hype"),
   L("Should people accused of fraud wear GPS monitors?", END),
  ]},
 {"title": "Affidavit Quotes Emylee Thai Text: \"Get Them Competing\" #shorts", "template": "document-led · FBI affidavit",
  "lines": [
   L("Haha, get them competing with each other. That is a text message an F-B-I affidavit attributes to Emylee Thai, in a September twenty twenty exchange with a marketer.", hook("h_haha", tag="FBI AFFIDAVIT · 2022", number="“GET THEM COMPETING”", label="TEXT QUOTED BY AN FBI AGENT|ALLEGATION, NOT A FINDING"), show="\"Haha, get them competing w[ith] each other.\" A text message an FBI affidavit attributes to Emylee Thai, in a September 2020 exchange with a marketer.", tone="hype"),
   L("The affidavit says marketers were paid for sending genetic-test samples to her Houston lab.", clip("khou_jun25_a", 30.0, KH)),
   L("It says another text from her read, bonus at one thousand, then five thousand.", clip("khou_jun25_a", 45.0, KH), show="It says another text from her read, bonus at 1,000, then 5,000."),
   L("Prosecutors allege about one hundred forty-two million dollars in claims. She is charged, not convicted.", clip("khou_jun23", 3.0, KH), show="Prosecutors allege about $142 million in claims. She is charged, not convicted.", tone="hype"),
   L("What do you make of the affidavit's account?", END),
  ]},
 {"title": "FBI Offered $150K for Emylee Thai: Charged, Not Convicted #shorts", "template": "footage-led · FBI and news",
  "lines": [
   L("A reward of up to one hundred fifty thousand dollars. That is what the F-B-I offered for Emylee Thai.", hook("h_photo", tag="FBI REWARD", number="$150,000", label="MOST WANTED FRAUDSTER|CHARGED, NOT CONVICTED"), show="A reward of up to $150,000. That is what the FBI offered for Emylee Thai.", tone="hype"),
   L("She is accused of a one hundred forty-two million dollar Medicare billing scheme, through a Houston lab.", clip("kvue_reward_b", 4.0, KV), show="She is accused of a $142 million Medicare billing scheme, through a Houston lab."),
   L("On September fourteenth, the F-B-I Director announced she had been arrested in Vietnam.", clip("fbi_sixth_a", 5.0, FS), show="On September 14, the FBI Director announced she had been arrested in Vietnam."),
   L("She was returned to Houston on December fourth. The Justice Department says she remains detained.", clip("vn_baosuckhoe_a", 6.0, VN), show="She was returned to Houston on December 4. The Justice Department says she remains detained.", tone="hype"),
   L("Does a reward list like this deter fugitives?", END),
  ]},
 {"title": "Affidavit: Employee Says Owner \"Had Even Shipped Her Dogs\" #shorts", "template": "document-led · trailer",
  "lines": [
   L("Had even shipped her dogs to Vietnam. That is what an employee told F-B-I agents in May twenty twenty-two, an affidavit says.", hook("h_dogs", tag="AFFIDAVIT · EMPLOYEE INTERVIEW, MAY 2022", number="VIETNAM", label="BEFORE THE ARREST|EMPLOYEE'S ACCOUNT"), show="Had even shipped her dogs to Vietnam. That is what an employee told FBI agents in May 2022, an affidavit says.", tone="hype"),
   L("The affidavit says the employee described Emylee Thai trying to open a new lab there.", clip("khou_jun25_a", 8.0, KH)),
   L("About seven months after that interview, the F-B-I says, her location monitor was removed, on December eighth, twenty twenty-two. The Justice Department alleges she cut it off and fled to Vietnam.", clip("khou_jun24_reward", 3.0, KH), show="About seven months after that interview, the FBI says, her location monitor was removed, on December 8, 2022. The Justice Department alleges she cut it off and fled to Vietnam.", tone="hype"),
   L("Full story on the channel.", END),
  ]},
]
for i, s in enumerate(shorts, 1):
    json.dump(s, open(os.path.join(HERE, f"short{i}.json"), "w"), indent=1, ensure_ascii=False)
    print(i, len(s["title"]), s["title"], sum(len(l["say"].split()) for l in s["lines"]), "words")
