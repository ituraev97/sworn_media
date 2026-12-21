#!/usr/bin/env python3
"""SWORN 036 — Andrew Mahn. Documents: D.N.H. 23-cr-17 (indictment, plea agreement) and N.D. Ill. 21-cr-177 (complaint) page crops (pdftoppm 150 dpi); re-typeset DOJ releases. -> img/*.jpg + hl.json"""
import json, os
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, 'img'); os.makedirs(OUT, exist_ok=True)
PG = '/home/claude/work/036/pages'; hl = {}
def page(pre, p): return Image.open(f'{PG}/{pre}-{p:02d}.png' if pre != 'ind' else f'{PG}/ind-{p}.png').convert('RGB') if os.path.exists(f'{PG}/{pre}-{p:02d}.png') or pre == 'ind' else Image.open(f'{PG}/{pre}-{p}.png').convert('RGB')
def crop(key, parts):
    strips = []
    for pre, p, y0, y1 in parts:
        try: im = Image.open(f'{PG}/{pre}-{p:02d}.png').convert('RGB')
        except FileNotFoundError: im = Image.open(f'{PG}/{pre}-{p}.png').convert('RGB')
        w, h = im.size; strips.append(im.crop((int(0.06 * w), int((y0 - 0.012) * h), int(0.94 * w), int((y1 + 0.012) * h))))
    W = strips[0].width; H = sum(s.height for s in strips) + 40 * (len(strips) - 1) + 2 * 60
    im = Image.new('RGB', (W, H), (243, 238, 227)); y = 60
    for s in strips: im.paste(s, (0, y)); y += s.height + 40
    sc = 1650 / W; im = im.resize((1650, int(H * sc))); im.save(f'{OUT}/{key}.jpg', quality=90)
    hl[key] = [key, round(50 / H, 4), round(1 - 50 / H, 4)]
crop('plea_hack', [('plea', 3, 0.585, 0.87), ('plea', 4, 0.115, 0.335)])
crop('plea_feat', [('plea', 4, 0.215, 0.34)])
crop('plea_pass', [('plea', 5, 0.315, 0.60)])
crop('plea_letter', [('plea', 5, 0.683, 0.84)])
crop('plea_sent', [('plea', 7, 0.615, 0.84)])
crop('cmp_sum', [('cmp', 3, 0.095, 0.60)])
crop('cmp_email', [('cmp', 4, 0.30, 0.56)])
crop('ind_c1', [('ind', 1, 0.44, 0.80)])
PAR = {
 'pl_h': ["Derry Man Pleads Guilty to Passport Fraud and Hacking a Telecommunications Company", "U.S. Attorney's Office, District of New Hampshire · Tuesday, November 28, 2023"],
 'pl_b': "Andrew Mahn, 28, pleaded guilty to one count of passport fraud and one count of wire fraud.  U.S. District Judge Landya B. McCafferty scheduled sentencing for March 7, 2024.  Mahn was charged with passport fraud by indictment in the District of New Hampshire on February 15, 2023.  Mahn was charged with hacking a telecommunications company by complaint in the Northern District of Illinois on March 17, 2021, and by indictment on October 4, 2021.",
 'pl_c': "While on release pending trial for hacking the telecommunications company, Mahn applied for a passport in a false name in Atkinson, New Hampshire.  He provided false documents, including a falsely generated New Hampshire birth certificate and state identification card.",
 'ar_h': ["Derry Man Indicted for Passport Fraud and Aggravated Identity Theft", "U.S. Attorney's Office, District of New Hampshire · Wednesday, May 3, 2023"],
 'ar_b': "Andrew Mahn, 28, was indicted on one count of making a false statement in a passport application, one count of false statements, and one count of aggravated identity theft.  Mahn was arrested on May 2, 2023 and is being held pending a detention hearing on May 4, 2023.  Mahn was previously charged with hacking in the Northern District of Illinois, and he was on pretrial release when he applied for the passport.",
 'ar_c': "The details contained in the charging documents are allegations. The defendant is presumed innocent unless and until proven guilty beyond a reasonable doubt in a court of law.",
}
def typeset(keys, fn):
    W = 1700; im = Image.new('RGB', (W, 4200), (243, 238, 227)); d = ImageDraw.Draw(im)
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
typeset(['pl_h', 'pl_b', 'pl_c'], 'doj_plea'); typeset(['ar_h', 'ar_b', 'ar_c'], 'doj_arrest')
json.dump(hl, open(os.path.join(HERE, 'hl.json'), 'w'), indent=1); print(json.dumps(hl))
