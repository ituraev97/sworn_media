import json, os, datetime
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); HL = json.load(open(os.path.join(HERE, "hl.json"))); POOL = {c["name"]: c for f in ("a","b","c","d") for c in json.load(open(os.path.join(HERE, f"footage_pool_{f}.json")))}
SKIP = set(json.load(open(os.path.join(HERE, "skip.json")))) if os.path.exists(os.path.join(HERE, "skip.json")) else set()
def hookimg(name, key, key2=None, extra=0.0, y=720):
    img, a, b = HL[key]
    if key2: b = HL[key2][2]
    im = Image.open(f"{HERE}/img/{img}.jpg").convert("RGB"); w, h = im.size
    y0 = max(0, int((a - 0.01 - extra) * h)); y1 = min(h, int((b + 0.01 + extra) * h)); crop = im.crop((0, y0, w, y1))
    s = 1020 / crop.width; crop = crop.resize((1020, max(1, int(crop.height * s))))
    bg = Image.new("RGB", (1080, 1920), (11, 11, 13)); bg.paste(crop, (30, y)); bg.save(f"{HERE}/img/{name}.jpg", quality=90)
hookimg("h_bets", "apr_bets", None, 0.0, 700); hookimg("h_vpn", "ind_p5", None, 0.0, 700); hookimg("h_vault", "ind_vault", None, 0.0, 640); hookimg("h_ship", "ind_ship", None, 0.0, 700)
def lab(n):
    c = POOL[n]; d = datetime.date.fromisoformat(c["date"]); return f"Source: {c['outlet']} · video posted {d.strftime('%b')} {d.day}, {d.year}"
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
 {"title": "Soldier's Maduro Bets: Guilty on 1 of 5 Counts #shorts", "template": "number reveal (verdict, footage-led)",
  "lines": [
   L("Prosecutors say a Special Forces Master Sergeant bet about thirty-three thousand dollars on Polymarket that Maduro would be out, and that it earned him four hundred nine thousand.", hook("h_bets", tag="CONVICTED ON 1 OF 5 COUNTS · DEC 18", number="$409,881", label="ALLEGED PROFIT · GANNON VAN DYKE"), show="Prosecutors say a Special Forces Master Sergeant bet about $33,000 on Polymarket that Maduro would be out, and that it earned him $409,000.", tone="hype"),
   L("A Manhattan jury convicted him of wire fraud.", clip("SeB437Drem0", 1, 2.0)),
   L("It acquitted him on the other four counts.", clip("ABFszZvRVlU", 1, 4.0)),
   L("The wire fraud count carries up to twenty years. Law Commentary reports sentencing is set for June twenty twenty-seven.", clip("Ri3nfiCd7ho", 1, 3.0), show="The wire fraud count carries up to 20 years. Law Commentary reports sentencing is set for June 2027."),
   L("Was that the right verdict?", END),
  ]},
 {"title": "13 Bets in 7 Days Before the Maduro Raid: The Indictment #shorts", "template": "document-led (indictment)",
  "lines": [
   L("Thirteen bets. Seven days. The indictment says every one was a yes.", hook("h_vpn", tag="INDICTMENT · ALLEGED", number="13 BETS", label="DEC 27 – JAN 2 · POLYMARKET"), show="13 bets. 7 days. The indictment says every one was a yes.", tone="hype"),
   L("It says he opened the account on December twenty-sixth, through a VPN with an exit point in a foreign country.", clip("WmUstAtavoQ", 1, 3.0), show="It says he opened the account on December 26, through a VPN with an exit point in a foreign country."),
   L("The last bet, it says, went in at nine fifty-eight on the night of January second.", clip("d9UxgwzfP_A", 1, 3.0), show="The last bet, it says, went in at 9:58 on the night of January 2."),
   L("Hours later, U.S. forces captured Maduro.", clip("Z5vyMmkejqk", 1, 4.0)),
   L("A jury convicted him on one count. Full case on the channel.", END),
  ]},
 {"title": "9:58 PM Bet, 4:21 AM Announcement: Convicted of Wire Fraud #shorts", "template": "timeline trailer (document-led)",
  "lines": [
   L("Nine fifty-eight p.m. The last Polymarket bet, the indictment says.", hook("h_ship", tag="INDICTMENT · JAN 2–3, 2026", number="9:58 PM", label="LAST BET · ALLEGED"), show="9:58 p.m. The last Polymarket bet, the indictment says.", tone="hype"),
   L("About four twenty-one a.m., the indictment says, President Trump announces the capture of Maduro.", clip("FhV4oU7Ttlc", 1, 4.0), show="About 4:21 a.m., the indictment says, President Trump announces the capture of Maduro."),
   L("Less than seven hours apart. The bettor, prosecutors say, was a soldier who helped plan the raid.", clip("kuSjMqN196Y", 1, 2.0)),
   L("Convicted of wire fraud. Cleared on four counts. Full story on the channel.", END),
  ]},
]
for i, s in enumerate(shorts, 1):
    json.dump(s, open(os.path.join(HERE, f"short{i}.json"), "w"), indent=1, ensure_ascii=False)
    print(i, len(s["title"]), s["title"], sum(len(l["say"].split()) for l in s["lines"]), "words")
