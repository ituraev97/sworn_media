#!/usr/bin/env python3
"""SWORN 027 — Mark Hunt (S.D. W.Va. 2:26-cr-00137). Documents: indictment pages (RECAP mirror archive.org gov.uscourts.wvsd.244428, 200-dpi PNG rasters H-NN.png in <recapdir>)
and a re-typeset copy of the USAO-SDWV Nov 16, 2026 release. usage: make_img.py <recapdir> -> img/*.jpg + hl.json (hl[key]=[img,y0,y1] page fractions)"""
import json, os, sys
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, 'img'); os.makedirs(OUT, exist_ok=True)
R = sys.argv[1]; hl = {}
def page(n):
    im = Image.open(f'{R}/H-{n:02d}.png').convert('RGB'); w, h = im.size
    im = im.resize((1650, int(h * 1650 / w))); name = f'd1_p{n:02d}'; im.save(f'{OUT}/{name}.jpg', quality=90); return name
P = {n: page(n) for n in (1, 2, 17, 19, 21, 23)}
# (page, y0, y1) from OCR line boxes
for k, (n, a, b) in {'cover': (1, 0.355, 0.415), 'count1': (1, 0.76, 0.82), 'qct': (2, 0.2205, 0.2695), 'nine': (17, 0.0864, 0.87),
                     'auditor': (19, 0.6368, 0.6495), 'bank': (19, 0.15, 0.37), 'fri18': (21, 0.4641, 0.6168), 'fri19': (21, 0.6377, 0.86), 'office': (19, 0.395, 0.6155), 'forfeit': (23, 0.3264, 0.5800), 'firm': (19, 0.8091, 0.8909)}.items():
    hl[k] = [P[n], a, b]
# re-typeset DOJ release (verbatim paragraphs)
PAR = {
 'head': ["Federal Grand Jury Indicts West Virginia State Auditor Mark Hunt and Office Employees on Property Theft and Bank Fraud Charges",
          "U.S. Attorney's Office, Southern District of West Virginia · Monday, November 16, 2026"],
 'cap': "“Public officials are entrusted to serve the people, not use their offices for personal benefit,” Capito said. “When there is evidence that trust has been violated, our office will follow the facts and enforce the law, regardless of title or position.”",
 'inel': "Multiple career employees within the State Auditor’s Office’s Land Division determined that all nine properties were legally ineligible for deed issuance because the purchaser had failed to make required payments and file required paperwork within the established statutory timeframes.",
 'over': "Over the objections of these career employees, Hunt, who took office in January 2025, personally signed and issued deeds for eight of the properties on March 28, 2025, and a deed for the ninth property on June 6, 2025, the indictments allege. Johns was hired as special counsel for the state auditor’s office, a full-time position, in June 2025.",
 'whis': "Caudill allegedly made materially false statements to Federal Bureau of Investigation (FBI) agents during an October 26, 2026, interview regarding the disputed tax deeds, including about whether he asked state auditor’s office staff “who will be the whistleblower” regarding the handling of the disputed tax deeds.",
 'fri': "Hoffman left her government duty station on Friday afternoons during the time period to perform paralegal and administrative work at the Mark A. Hunt & Associates law firm. These counts further allege that Hunt, and Cole also frequently worked with Hoffman on Fridays at the law firm during state business hours.",
 'pres': "An indictment is merely an allegation, and all defendants are presumed innocent unless and until proven guilty beyond a reasonable doubt in a court of law."}
def typeset(keys, fn):
    W = 1700; im = Image.new('RGB', (W, 3000), (243, 238, 227)); d = ImageDraw.Draw(im)
    fb = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf', 50); ft = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf', 56)
    def wrap(t, f, w):
        out = []; line = ''
        for wd in t.split():
            if d.textlength(line + ' ' + wd, font=f) > w: out.append(line); line = wd
            else: line = (line + ' ' + wd).strip()
        out.append(line); return out
    y = 110; spans = {}
    for k in keys:
        txts = PAR[k] if isinstance(PAR[k], list) else [PAR[k]]; y0 = y
        for i, t in enumerate(txts):
            f = ft if (k == 'head' and i == 0) else fb
            for ln in wrap(t, f, W - 240): d.text((120, y), ln, font=f, fill=(20, 24, 40)); y += int(f.size * 1.35)
            y += 20
        spans[k] = (y0 - 14, y - 10); y += 50
    H = y + 80; im = im.crop((0, 0, W, H)); im.save(f'{OUT}/{fn}.jpg', quality=92)
    for k, (a, b) in spans.items(): hl[k] = [fn, round(a / H, 4), round(b / H, 4)]
typeset(['head', 'cap', 'pres'], 'doj_a'); typeset(['inel', 'over'], 'doj_b'); typeset(['whis'], 'doj_c'); typeset(['fri'], 'doj_d')
json.dump(hl, open(os.path.join(HERE, 'hl.json'), 'w'), indent=1); print(json.dumps(hl))
