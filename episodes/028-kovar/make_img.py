#!/usr/bin/env python3
"""SWORN 028 — Brent Kovar / Profit Connect. Documents: court-authored pages from RECAP mirrors (archive.org gov.uscourts.nvd.151185 SEC v. Profit Connect, Dkt 9;
gov.uscourts.nvd.173057 U.S. v. Kovar, Dkt 68, 121) rasterised at 150 dpi, and a re-typeset copy of the USAO-NV Nov 30, 2026 release.
usage: make_img.py <recapdir> <pagesdir> -> img/*.jpg + hl.json (hl[key]=[img,y0,y1] page fractions)"""
import json, os, re, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, 'img'); os.makedirs(OUT, exist_ok=True)
R, PG = sys.argv[1], sys.argv[2]; hl = {}
def lines(pdf, p):
    h = subprocess.run(['pdftotext', '-f', str(p), '-l', str(p), '-bbox', f'{R}/{pdf}', '-'], capture_output=True, text=True).stdout
    H = float(re.search(r'<page width="[\d.]+" height="([\d.]+)"', h)[1]); L = {}
    for m in re.finditer(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</word>', h):
        if float(m[1]) / 612 > 0.075 or True: L.setdefault(round(float(m[2]) / H, 2), []).append((float(m[1]), m[5], float(m[4]) / H, float(m[2]) / H))
    out = []
    for y in sorted(L):
        ws = sorted(L[y]); out.append((' '.join(w[1] for w in ws if not re.fullmatch(r'\d{1,2}', w[1]) or w[0] > 80), min(w[3] for w in ws), max(w[2] for w in ws)))
    return out
def span(pdf, p, a, b):
    ls = lines(pdf, p); y0 = y1 = None
    for t, t0, t1 in ls:
        if y0 is None and a in t: y0 = t0
        if y0 is not None and b in t: y1 = t1; break
    assert y0 is not None and y1 is not None, (pdf, p, a, b)
    return round(y0 - 0.006, 4), round(y1 + 0.006, 4)
def save(src, name):
    im = Image.open(src).convert('RGB'); w, h = im.size; im = im.resize((1650, int(h * 1650 / w))); im.save(f'{OUT}/{name}.jpg', quality=90); return name
T = 'gov.uscourts.nvd.151185.9.0.pdf'; O = 'gov.uscourts.nvd.173057.68.0.pdf'; M = 'gov.uscourts.nvd.173057.121.0.pdf'
def mask_joy(n):
    h = subprocess.run(['pdftotext', '-f', str(n), '-l', str(n), '-bbox', f'{R}/{T}', '-'], capture_output=True, text=True).stdout
    pw, ph = [float(x) for x in re.search(r'<page width="([\d.]+)" height="([\d.]+)"', h).groups()]
    ws = [(float(m[1]), float(m[2]), float(m[3]), float(m[4]), m[5]) for m in re.finditer(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</word>', h)]
    im = Image.open(f'{PG}/tro-{n:02d}.png').convert('RGB'); sx = im.width / pw; sy = im.height / ph; d = ImageDraw.Draw(im)
    for i, w in enumerate(ws):
        if w[4] in ('Joy', 'Joy’s'):
            x0 = w[0]
            if i and ws[i - 1][4] == 'and' and abs(ws[i - 1][1] - w[1]) < 3: x0 = ws[i - 1][0]
            d.rectangle([x0 * sx - 3, w[1] * sy - 2, w[2] * sx + 3, w[3] * sy + 2], fill=(20, 24, 40))
    im.save(f'{PG}/trom-{n:02d}.png')
for n in (4, 5, 6, 7, 10, 11): mask_joy(n); save(f'{PG}/trom-{n:02d}.png', f'tro_p{n:02d}')
for n in (1, 2): save(f'{PG}/o68-{n:02d}.png', f'o68_p{n:02d}')
for n in (1, 2): save(f'{PG}/min-{n}.png', f'min_p{n}')
def add(k, img, pdf, p, a, b): hl[k] = [img] + list(span(pdf, p, a, b))
add('pitch', 'tro_p04', T, 4, 'Defendants’ pitch is', 'put money into that account')
add('seat', 'tro_p04', T, 4, 'seat, i.e.', 'put money into that account')
add('accts', 'tro_p04', T, 4, 'Profit Connect offers various', 'interest.')
add('dep', 'tro_p04', T, 4, 'than $12,000,000', 'May 2018 and')
add('noinv', 'tro_p05', T, 5, 'April 2021, she', 'trades.')
add('resv', 'tro_p05', T, 5, 'Zaldivar declares that deposits', 'have also picked up speed')
add('alarm', 'tro_p05', T, 5, 'that account when', 'have also picked up speed')
add('paid', 'tro_p06', T, 6, 'But promoters aren', 'paltry $629,729')
add('promo', 'tro_p06', T, 6, 'The Commission contends', 'disbursed to individuals')
add('sky', 'tro_p07', T, 7, 'Finally, the Commission', 'Fla)')
add('w1000', 'tro_p11', T, 11, 'and decodes only', 'compounding.')
add('prima', 'tro_p11', T, 11, 'Despite Brent Kovar', 'picking up speed')
add('wd', 'tro_p11', T, 11, 'But defendants', 'compounding.')
add('sky2', 'tro_p07', T, 7, 'appears to have been permanently', 'Fla)')
add('fish', 'o68_p01', O, 1, 'But Kovar doesn', 'deny his motion')
add('min2', 'min_p2', M, 2, 'Brent Kovar is sworn', 'Brister')
add('yt', 'tro_p10', T, 10, 'The Commission also provides the transcript', 'the system')
add('ponzi', 'o68_p01', O, 1, 'Kovar also moves in limine', 'too.')
add('start', 'o68_p02', O, 2, 'The SEC began investigating', 'July 8, 2021')
add('tri', 'o68_p01', O, 1, 'Defendant Brent Kovar is less than', 'money-laundering charges')
add('minutes', 'min_p1', M, 1, 'PROCEEDINGS: Jury Trial', 'Court convenes')
add('testify', 'min_p1', M, 1, 'Defendant is sworn', 'he will testify')
# re-typeset DOJ release (verbatim paragraphs)
PAR = {
 'head': ["Las Vegas Business Owner Sentenced to 12 Years in Prison for $24 Million Cryptocurrency Ponzi Scheme", "U.S. Attorney's Office, District of Nevada · Monday, November 30, 2026"],
 'lead': "A Las Vegas business owner, who falsely represented that his company was a profitable artificial intelligence company that mined cryptocurrency, was sentenced today by United States District Judge Jennifer A. Dorsey to 144 months in prison to be followed by three years of supervised release for fraudulently obtaining $24 million from at least 400 investors. The government recommended a sentence of 262 months in prison.",
 'trial': "As proven during a nine-day trial, Kovar falsely represented the company as a profitable company that paid investors a fixed rate of return of 15% to 30% APR and provided a 100% money-back guarantee. As part of the scheme, he falsely represented that Profit Connect was backed by hundreds of millions of dollars in cryptocurrency reserves.",
 'knew': "Kovar knew his company was not profitable, had no reserves, did not and could not pay the fixed rates of return to investors, and had no legitimate means for the money-back guarantee. He used investor money to operate Profit Connect, to buy gifts for employees, to buy a house for himself, and to repay investors as if those repayments came from mining cryptocurrency and verifying cryptocurrency transactions.",
 'jury': "In August 2026, a jury convicted Kovar of 11 counts of wire fraud; two counts of mail fraud; and two counts of money laundering."}
def typeset(keys, fn):
    W = 1700; im = Image.new('RGB', (W, 3200), (243, 238, 227)); d = ImageDraw.Draw(im)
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
typeset(['head', 'lead'], 'doj_a'); typeset(['trial', 'knew'], 'doj_b'); typeset(['jury'], 'doj_c')
json.dump(hl, open(os.path.join(HERE, 'hl.json'), 'w'), indent=1); print(json.dumps(hl))
# --- DOJ evidence photos (300 px originals from the release, shown on a board at 2.4x, captions verbatim) ---
PH = '/home/claude/work/028/src/photos'
CAP = {1: "Profit Connect Data Center - Defendant's Office", 2: "Profit Connect Data Center – Truck and R2D2", 3: 'Alleged tube "supercomputer" at back', 4: 'Photo of Profit Connect – Dune Buggies at front and Row of alleged tube "supercomputers" at back'}
def board(ids, fn):
    W = 1700; sc = 2.6; im = Image.new('RGB', (W, 1000), (243, 238, 227)); d = ImageDraw.Draw(im)
    f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf', 34); f2 = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf', 28)
    d.text((70, 40), 'PHOTOS OF PROFIT CONNECT DATA CENTER · U.S. v. KOVAR · U.S. Attorney’s Office, D. Nev., Nov. 30, 2026', font=f2, fill=(90, 70, 20))
    for i, n in enumerate(ids):
        p = Image.open(f'{PH}/dc{n}.png').convert('RGB'); p = p.resize((int(p.width * sc), int(p.height * sc)), Image.LANCZOS)
        x = 70 + i * 820; im.paste(p, (x, 110))
        t = CAP[n]; y = 110 + p.height + 22; line = ''
        for wd in t.split():
            if d.textlength(line + ' ' + wd, font=f) > 760: d.text((x, y), line, font=f, fill=(20, 24, 40)); y += 44; line = wd
            else: line = (line + ' ' + wd).strip()
        d.text((x, y), line, font=f, fill=(20, 24, 40))
    im.crop((0, 0, W, 940)).save(f'{OUT}/{fn}.jpg', quality=92); hl['ph_' + fn[-1]] = [fn, 0.1, 0.9]
board([1, 2], 'photos_a'); board([3, 4], 'photos_b')
json.dump(hl, open(os.path.join(HERE, 'hl.json'), 'w'), indent=1)
