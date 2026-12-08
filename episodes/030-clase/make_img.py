#!/usr/bin/env python3
"""SWORN 030 — Emmanuel Clase / Luis Ortiz. Documents: U.S. v. Clase de la Cruz & Ortiz Ribera, 1:25-cr-00346 (E.D.N.Y.), Dkt 1 indictment (DOJ-hosted PDF) pages at 190 dpi;
re-typeset DOJ EDNY release (Nov 9, 2025). usage: make_img.py <srcdir with ind.pdf> <pagesdir> -> img/*.jpg + hl.json"""
import json, os, re, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, 'img'); os.makedirs(OUT, exist_ok=True)
R, PG = sys.argv[1:3]; hl = {}; A = 'ind.pdf'
subprocess.run(['pdftoppm', '-r', '190', '-png', f'{R}/{A}', f'{PG}/i'], check=True)
def lines(p):
    h = subprocess.run(['pdftotext', '-f', str(p), '-l', str(p), '-bbox', f'{R}/{A}', '-'], capture_output=True, text=True).stdout
    H = float(re.search(r'<page width="[\d.]+" height="([\d.]+)"', h)[1]); L = {}
    for m in re.finditer(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</word>', h):
        L.setdefault(round(float(m[2]) / H, 2), []).append((float(m[1]), m[5], float(m[4]) / H, float(m[2]) / H))
    out = []
    for y in sorted(L):
        ws = sorted(L[y]); out.append((' '.join(w[1] for w in ws), min(w[3] for w in ws), max(w[2] for w in ws)))
    return out
def span(p, a, b):
    y0 = y1 = None
    for t, t0, t1 in lines(p):
        tt = t.replace(' ', '')
        if y0 is None and a.replace(' ', '') in tt: y0 = t0
        if y0 is not None and b.replace(' ', '') in tt: y1 = t1; break
    assert y0 is not None and y1 is not None, (p, a, b)
    return round(y0 - 0.006, 4), round(y1 + 0.006, 4)
def save(n, name):
    im = Image.open(f'{PG}/i-{n:02d}.png').convert('RGB'); w, h = im.size; im = im.resize((1650, int(h * 1650 / w))); im.save(f'{OUT}/{name}.jpg', quality=90)
for n in (1, 5, 6, 7, 8, 12, 14, 16, 17): save(n, f'ind_p{n:02d}')
def add(k, img, p, a, b): hl[k] = [img] + list(span(p, a, b))
add('intro', 'ind_p01', 1, 'The defendants', 'betrayed')
add('won450', 'ind_p05', 5, 'wagers made', 'Overall, the Bettors won')
add('mets', 'ind_p05', 5, 'For example, on or about May 19', 'would be faster than 94.95')
add('apr12', 'ind_p07', 7, 'Beginning in or around April 2025', 'a red box')
add('sendit', 'ind_p08', 8, 'The following day', 'for repairs')
add('parlay', 'ind_p12', 12, 'To generate larger', 'eighth, Bettor')
add('june15', 'ind_p14', 14, 'was scheduled to be the starting', 'first pitch in the second')
add('horse', 'ind_p16', 16, 'a photograph of a receipt', 'horse. You got')
add('bank', 'ind_p17', 17, 'bank security camera', '$50,000')
add('june27', 'ind_p17', 17, 'In advance of the', 'payout for the Bettors')
add('agreed', 'ind_p05', 5, 'Beginning in or around May 2023', 'pitches on the Betting')
hl['twins'] = ['ind_p06', 0.20, 0.58]; hl['redsox'] = ['ind_p07', 0.09, 0.44]; hl['apr12img'] = ['ind_p08', 0.04, 0.40]
hl['may13'] = ['ind_p12', 0.33, 0.66]; hl['ortizpitch'] = ['ind_p17', 0.57, 0.79]
PAR = {
 'head': ["Two Current Major League Baseball Players Charged in Sports Betting and Money Laundering Conspiracy", "U.S. Attorney’s Office, Eastern District of New York · Sunday, November 9, 2025"],
 'charged': "Earlier today, at the federal courthouse in Brooklyn, an indictment was unsealed charging two defendants, Emmanuel Clase de la Cruz and Luis Leandro Ortiz Ribera, with wire fraud conspiracy, honest services wire fraud conspiracy, conspiracy to influence sporting contests by bribery, and money laundering conspiracy, for their alleged roles in a scheme to rig bets on pitches thrown during Major League Baseball (MLB) games.",
 'nocella': "“As alleged, the defendants sold that trust to gamblers by fixing pitches. In doing so, the defendants deprived the Cleveland Guardians and Major League Baseball of their honest services. They defrauded the online betting platforms where the bets were placed. And they betrayed America’s pastime.” — U.S. Attorney Joseph Nocella, Jr.",
 'bt': "To ensure certain pitches were called as balls, Clase threw many of them in the dirt, well outside the strike zone. The bettors used the advanced, inside information that Clase provided about his future pitches to wager thousands of dollars at online sportsbooks.",
 'total': "In total, by rigging pitches, Clase caused his co-conspirator bettors to win at least $400,000 in fraudulent wagers.",
 'ortiz': "In or around June 2025, Ortiz, a starting pitcher for the Cleveland Guardians, joined the criminal scheme. Together with Clase, Ortiz agreed in advance to throw balls (instead of strikes) on pitches in two games in exchange for bribes and kickbacks.",
 'max': "If convicted, each defendant faces a maximum sentence of 20 years’ imprisonment on the wire fraud conspiracy count, 20 years’ imprisonment on the honest services wire fraud conspiracy count, five years’ imprisonment on the conspiracy to influence sporting contests by bribery count, and 20 years’ imprisonment on the money laundering conspiracy count.",
 'presume': "The charges in the indictment are allegations and the defendants are presumed innocent unless and until proven guilty.",
}
def typeset(keys, fn):
    W = 1700; im = Image.new('RGB', (W, 4200), (243, 238, 227)); d = ImageDraw.Draw(im)
    fb_ = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf', 46); ft = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf', 54)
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
            f = ft if (k == 'head' and i == 0) else fb_
            for ln in wrap(t, f, W - 240): d.text((120, y), ln, font=f, fill=(20, 24, 40)); y += int(f.size * 1.35)
            y += 20
        spans[k] = (y0 - 14, y - 10); y += 46
    H = y + 70; im = im.crop((0, 0, W, H)); im.save(f'{OUT}/{fn}.jpg', quality=92)
    for k, (a, b) in spans.items(): hl[k] = [fn, round(a / H, 4), round(b / H, 4)]
typeset(['head', 'charged'], 'doj_a'); typeset(['bt', 'total', 'ortiz'], 'doj_b'); typeset(['nocella', 'presume'], 'doj_c'); typeset(['max'], 'doj_d')
json.dump(hl, open(os.path.join(HERE, 'hl.json'), 'w'), indent=1); print(json.dumps(hl))
