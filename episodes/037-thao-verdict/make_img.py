#!/usr/bin/env python3
"""SWORN 037 — Sheng Thao verdict. Documents: indictment (N.D. Cal., filed Jan 9, 2025, DOJ media 1385311, pdftoppm 150 dpi) page crops;
re-typeset DOJ releases (Jan 17, 2025 / Dec 22, 2026). -> img/*.jpg + hl.json"""
import json, os
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, 'img'); os.makedirs(OUT, exist_ok=True)
PG = '/home/claude/work/thao'; hl = {}
def crop(key, parts):
    strips = []
    for p, y0, y1 in parts:
        im = Image.open(f'{PG}/ip-{p:02d}.png').convert('RGB'); w, h = im.size
        strips.append(im.crop((int(0.06 * w), int((y0 - 0.012) * h), int(0.94 * w), int((y1 + 0.012) * h))))
    W = strips[0].width; H = sum(s.height for s in strips) + 40 * (len(strips) - 1) + 2 * 60
    im = Image.new('RGB', (W, H), (243, 238, 227)); y = 60
    for s in strips: im.paste(s, (0, y)); y += s.height + 40
    sc = 1650 / W; im = im.resize((1650, int(H * sc))); im.save(f'{OUT}/{key}.jpg', quality=90)
    hl[key] = [key, round(50 / H, 4), round(1 - 50 / H, 4)]
crop('ind_cap', [(1, 0.455, 0.74)])
crop('ind_over', [(2, 0.05, 0.395)])
crop('ind_text', [(5, 0.33, 0.62)])
crop('ind_jail', [(7, 0.28, 0.44)])
crop('ind_deal', [(7, 0.925, 0.975), (8, 0.04, 0.215)])
# deal points list with the websites line painted out (names of private opponents)
_p = Image.open(f'{PG}/ip-08.png').convert('RGB'); _w, _h = _p.size
ImageDraw.Draw(_p).rectangle((int(0.05 * _w), int(0.562 * _h), int(0.95 * _w), int(0.584 * _h)), fill=(255, 255, 255)); _p.save(f'{PG}/ip-08b.png')
_o = Image.open(f'{PG}/ip-08.png'); Image.open(f'{PG}/ip-08b.png').save(f'{PG}/ip-99.png')
crop('ind_pts', [(99, 0.43, 0.75)])
crop('ind_dealis', [(12, 0.375, 0.64)])
crop('ind_rent', [(13, 0.485, 0.80)])
crop('ind_lie', [(13, 0.82, 0.96), (14, 0.05, 0.22)])
PAR = {
 'v_h': ["Former Oakland Mayor Sheng Thao, Thao\u2019s Longtime Partner, and Two Local Businessmen Convicted of Bribery and Fraud Offenses", "U.S. Attorney\u2019s Office, Northern District of California \u00b7 Tuesday, December 22, 2026"],
 'v_b': "OAKLAND \u2013 A federal jury today convicted Mayor Sheng Thao, her longtime romantic partner Andre Jones, and local businessmen David Trung Duong and Andy Hung Duong of bribery and fraud offenses.  The jury\u2019s verdict follows a two-month trial before Chief U.S. District Judge Yvonne Gonzalez Rogers.",
 'v_m': "In exchange, David and Andy Duong promised to and did fund a $75,000 negative mailer campaign targeting Thao\u2019s opponents in the mayoral election, and made $95,000 in payments to Jones for a no-show job with their housing company, with the promise of additional payments, all intended for the benefit of Thao and Jones.",
 'v_c': "The jury convicted the defendants of one count of conspiracy to commit bribery in violation of 18 U.S.C. \u00a7 371; one count of bribery concerning programs receiving federal funds; one count of conspiracy to commit honest services mail and wire fraud; and two counts of honest services wire fraud.  Sheng Thao and Andy Duong were also convicted of one count of honest services mail fraud.",
 'v_q': "\u201cPublic service is a public trust.  And the hardworking families of the City of Oakland deserve elected officials who put the interests of the people above their own.  The former mayor betrayed that trust and, today, a jury held her accountable,\u201d said United States Attorney Craig Missakian.",
 'v_p': "The defendants face a maximum sentence of 20 years in prison for each count under 18 U.S.C. \u00a7 1349, 18 U.S.C. \u00a7 1341, and 18 U.S.C. \u00a7 1343, a maximum sentence of 10 years in prison for each count under 18 U.S.C. \u00a7\u00a7 666(a)(1)(B) and (a)(2), and a maximum of five years in prison for the count under 18 U.S.C. \u00a7 371.  Any sentence would be imposed by the court after consideration of the U.S. Sentencing Guidelines.",
 'i_h': ["Former Oakland Mayor Sheng Thao, Thao\u2019s Longtime Partner, And Two Local Businessmen Charged With Bribery Offenses", "U.S. Attorney\u2019s Office, Northern District of California \u00b7 Friday, January 17, 2025"],
 'i_b': "OAKLAND \u2013 An eight-count indictment was unsealed today charging former Oakland Mayor Sheng Thao, her longtime romantic partner Andre Jones, and local businessmen David Trung Duong and Andy Hung Duong with bribery offenses, and charging Andy Duong with making false statements to government agents.",
 'i_c': "An indictment merely alleges that crimes have been committed, and all defendants are presumed innocent until proven guilty beyond a reasonable doubt.",
}
def typeset(keys, fn):
    W = 1700; im = Image.new('RGB', (W, 5200), (243, 238, 227)); d = ImageDraw.Draw(im)
    fb_ = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf', 46); ft = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf', 54); fs = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf', 34)
    def wrap(t, f, w):
        out = []; line = ''
        for wd in t.split():
            if d.textlength(line + ' ' + wd, font=f) > w: out.append(line); line = wd
            else: line = (line + ' ' + wd).strip()
        out.append(line); return out
    y = 100; spans = {}
    for k in keys:
        txts = PAR[k] if isinstance(PAR[k], list) else [PAR[k]]; y0 = y
        for i, t in enumerate(txts):
            f = ft if (k.endswith('_h') and i == 0) else (fs if k.endswith('_h') else fb_)
            col = (20, 24, 40) if f is not fs else (70, 70, 80)
            for ln in wrap(t, f, W - 240): d.text((120, y), ln, font=f, fill=col); y += int(f.size * 1.35)
            y += 20
        spans[k] = (y0 - 14, y - 10); y += 46
    H = y + 70; im = im.crop((0, 0, W, H)); im.save(f'{OUT}/{fn}.jpg', quality=92)
    for k, (a, b) in spans.items(): hl[k] = [fn, round(a / H, 4), round(b / H, 4)]
typeset(['v_h', 'v_b', 'v_m', 'v_c', 'v_q', 'v_p'], 'doj_verdict'); typeset(['i_h', 'i_b', 'i_c'], 'doj_indict')
json.dump(hl, open(os.path.join(HERE, 'hl.json'), 'w'), indent=1); print(json.dumps(hl))
