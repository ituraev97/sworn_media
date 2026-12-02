import json, os
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); HL = json.load(open(os.path.join(HERE, "hl.json")))
def hookimg(name, key, extra=0.0):
    img, a, b = HL[key]; im = Image.open(f"{HERE}/img/{img}.jpg").convert("RGB"); w, h = im.size
    y0 = max(0, int((a - 0.03 - extra) * h)); y1 = min(h, int((b + 0.03 + extra) * h)); crop = im.crop((0, y0, w, y1))
    s = 1020 / crop.width; crop = crop.resize((1020, max(1, int(crop.height * s))))
    bg = Image.new("RGB", (1080, 1920), (11, 11, 13)); bg.paste(crop, (30, 760)); bg.save(f"{HERE}/img/{name}.jpg", quality=90)
hookimg("h_over", "over", 0.01); hookimg("h_fri", "fri18", 0.02); hookimg("h_count1", "count1", 0.01); hookimg("h_cover", "cover", 0.05)
def clip(n, frm, label): return dict(type="clip", file=f"footage/{n}.mp4", **{"from": frm}, label=label)
def L(say, scene=None, show=None, tone="normal"):
    d = {"say": say, "tone": tone}
    if show: d["show"] = show
    if scene: d["scene"] = scene
    return d
def hook(img, **kw):
    d = dict(type="hook", img=f"img/{img}.jpg", pos="50% 0%", zoom=1.0); d.update(kw); return d
DJ = "Source: U.S. Attorney's Office, S.D. W.Va. · press conference on the indictment · Nov 16, 2026"
WC = "Source: WCHS-TV · federal prosecutors discuss the indictment · Nov 16, 2026"
WO = "Source: WOWK 13 News · Auditor Mark Hunt federally indicted · Nov 16, 2026"
WZ = "Source: WSAZ NewsChannel 3 · Hunt indicted by a federal grand jury · Nov 16, 2026"
PL = "Source: WCHS-TV · state auditor pleads not guilty · Nov 30, 2026"
PW = "Source: WOWK 13 News · Hunt and co-defendants plead not guilty · Nov 30, 2026"
PZ = "Source: WSAZ NewsChannel 3 · Hunt pleads not guilty to federal charges · Nov 30, 2026"
GV = "Source: WCHS-TV · governor calls for lawmakers to consider impeachment · Nov 19, 2026"
GW = "Source: WOWK 13 News · governor calls on the House to consider impeachment · Nov 17, 2026"
GZ = "Source: WSAZ NewsChannel 3 · governor calls for impeachment consideration · Nov 17, 2026"
FZ = "Source: WSAZ NewsChannel 3 · Auditor Hunt faces federal charges · Nov 17, 2026"
shorts = [
 {"title": "9 Deeds: Feds Say WV's Auditor Signed Over Staff Objections #shorts", "template": "number reveal (document hook, footage-led)",
  "lines": [
   L("Nine property deeds. Federal prosecutors say West Virginia's State Auditor signed them over his own staff's objections.", hook("h_over", tag="INDICTED NOV 16", number="9 DEEDS", label="MARK HUNT|WV STATE AUDITOR"), show="Nine property deeds. Federal prosecutors say West Virginia's State Auditor signed them over his own staff's objections.", tone="hype"),
   L("Mark Hunt is a lawyer and a former state senator. He took office as auditor in January twenty twenty-five.", clip("wsaz_fed_01", 3.0, FZ), show="Mark Hunt is a lawyer and a former state senator. He took office as auditor in January 2025."),
   L("The U.S. Attorney's Office says career employees found all nine properties ineligible for deeds.", clip("doj_pc_02", 8.0, DJ)),
   L("The indictment charges Hunt with theft of property on nine counts, and bank fraud on a tenth.", clip("wchs_pc_03", 6.0, WC), tone="hype"),
   L("Hunt says he is innocent. On November thirtieth he pleaded not guilty. An indictment is an allegation; he is presumed innocent.", clip("wchs_plea_01", 8.0, PL), show="Hunt says he is innocent. On November 30 he pleaded not guilty. An indictment is an allegation; he is presumed innocent.", tone="calm"),
   L("Should an indicted official step aside before trial?", dict(type="end", cta="FULL CASE ON THE CHANNEL")),
  ]},
 {"title": "Every Friday Afternoon: The Count Ten Bank Fraud Charge #shorts", "template": "document-led · timecards",
  "lines": [
   L("Every Friday afternoon. That is when, the indictment says, a state employee left her duty station to work at the Auditor's private law firm.", hook("h_fri", tag="COUNT TEN · BANK FRAUD", number="FRIDAYS", label="WV STATE AUDITOR'S OFFICE|INDICTMENT"), show="Every Friday afternoon. That is when, the indictment says, a state employee left her duty station to work at the Auditor's private law firm.", tone="hype"),
   L("The indictment says she did not use accumulated leave for those afternoons. She was paid her regular state wages.", clip("wowk_ind_02", 6.0, WO)),
   L("It says the Auditor, Mark Hunt, and his deputy chief of staff knew she was being paid while working at the firm.", clip("wsaz_pc_02", 8.0, WZ)),
   L("The charge is bank fraud. The indictment says the scheme ran from May twenty twenty-five to at least September twenty twenty-six.", clip("wchs_ind_02", 10.0, "Source: WCHS-TV · state auditor and office employees indicted · Nov 17, 2026"), show="The charge is bank fraud. The indictment says the scheme ran from May 2025 to at least September 2026.", tone="hype"),
   L("Hunt pleaded not guilty. If convicted, bank fraud carries up to thirty years.", clip("wowk_plea_02", 10.0, PW), show="Hunt pleaded not guilty. If convicted, bank fraud carries up to 30 years.", tone="calm"),
   L("Is that a gray area, or something a jury should decide?", dict(type="end", cta="FULL CASE ON THE CHANNEL")),
  ]},
 {"title": "Governor: Lawmakers Should Consider Impeaching WV Auditor #shorts", "template": "footage-led · reaction",
  "lines": [
   L("The governor of West Virginia wants lawmakers to consider impeaching the State Auditor.", hook("h_cover", tag="INDICTED NOV 16", number="IMPEACH?", label="MARK HUNT|WV STATE AUDITOR"), tone="hype"),
   L("Governor Patrick Morrisey made the call within days of the federal indictment of Mark Hunt.", clip("wsaz_gov_01", 2.0, GZ)),
   L("The House Speaker called for Hunt to resign within an hour of the announcement, West Virginia Watch reported.", clip("wowk_gov_01", 10.0, GW)),
   L("Hunt said he is innocent, and that he will keep serving. An indictment is an allegation; he is presumed innocent.", clip("wchs_gov_01", 20.0, GV)),
   L("WV MetroNews reports the House could begin impeachment proceedings in January 2027.", clip("wchs_gov_03", 30.0, GV), tone="calm"),
   L("Should he resign before trial?", dict(type="end", cta="FULL CASE ON THE CHANNEL")),
  ]},
 {"title": "Feb. 2 Trial Date: WV Auditor's 10-Count Federal Case #shorts", "template": "timeline · trailer",
  "lines": [
   L("February second, twenty twenty-seven. That is the trial date for West Virginia's State Auditor.", hook("h_count1", tag="TRIAL DATE SET", number="FEB 2", label="MARK HUNT|10 FEDERAL COUNTS"), show="February 2, 2027. That is the trial date for West Virginia's State Auditor.", tone="hype"),
   L("Mark Hunt was indicted on ten counts, nine of theft of property, and one of bank fraud.", clip("wchs_plea_02", 14.0, PL)),
   L("He pleaded not guilty on November thirtieth, and was released on a ten thousand dollar unsecured bond.", clip("wowk_plea_01", 12.0, PW), show="He pleaded not guilty on November 30, and was released on a $10,000 unsecured bond."),
   L("Prosecutors say he signed nine deeds over his own career staff's objections. Hunt says he is innocent, and is presumed innocent.", clip("doj_pc_04", 12.0, DJ), tone="hype"),
   L("Full story on the channel.", dict(type="end", cta="FULL CASE ON THE CHANNEL")),
  ]},
]
for i, s in enumerate(shorts, 1):
    json.dump(s, open(os.path.join(HERE, f"short{i}.json"), "w"), indent=1, ensure_ascii=False)
    print(i, len(s["title"]), s["title"], sum(len(l["say"].split()) for l in s["lines"]), "words")
