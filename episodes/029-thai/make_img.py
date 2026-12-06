#!/usr/bin/env python3
"""SWORN 029 — Emylee Thai / ApolloMDx. Documents: FBI complaint affidavit (RECAP gov.uscourts.txsd.1880218, U.S. v. Thai, 4:22-cr-00329, Dkt 1, filed 06/04/22) pages 8, 10, 12, 13 at 150 dpi;
re-typeset copies of the DOJ release (Dec 4, 2026) and the FBI Most Wanted Fraudsters page text (api.fbi.gov); DOJ photo of Thai in FBI custody (federal work).
usage: make_img.py <recapdir> <pagesdir> <srcdir> -> img/*.jpg + hl.json"""
import json, os, re, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, 'img'); os.makedirs(OUT, exist_ok=True)
R, PG, SRC = sys.argv[1:4]; hl = {}
A = 'aff.pdf'
def lines(pdf, p):
    h = subprocess.run(['pdftotext', '-f', str(p), '-l', str(p), '-bbox', f'{R}/{pdf}', '-'], capture_output=True, text=True).stdout
    H = float(re.search(r'<page width="[\d.]+" height="([\d.]+)"', h)[1]); L = {}
    for m in re.finditer(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</word>', h):
        L.setdefault(round(float(m[2]) / H, 2), []).append((float(m[1]), m[5], float(m[4]) / H, float(m[2]) / H))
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
def mask_email(n):
    h = subprocess.run(['pdftotext', '-f', str(n), '-l', str(n), '-bbox', f'{R}/{A}', '-'], capture_output=True, text=True).stdout
    pw, ph = [float(x) for x in re.search(r'<page width="([\d.]+)" height="([\d.]+)"', h).groups()]
    im = Image.open(f'{PG}/aff-{n:02d}.png').convert('RGB'); sx = im.width / pw; sy = im.height / ph; d = ImageDraw.Draw(im)
    for m in re.finditer(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</word>', h):
        if '@' in m[5] or 'gmail' in m[5]: d.rectangle([float(m[1]) * sx - 4, float(m[2]) * sy - 3, float(m[3]) * sx + 4, float(m[4]) * sy + 3], fill=(20, 24, 40))
    im.save(f'{PG}/aff-{n:02d}m.png')
mask_email(7)
for n in (5, 6, 9, 10, 12, 13, 8): save(f'{PG}/aff-{n:02d}.png', f'aff_p{n:02d}')
save(f'{PG}/aff-07m.png', 'aff_p07')
def add(k, img, p, a, b): hl[k] = [img] + list(span(A, p, a, b))
add('complaints', 'aff_p07', 7, 'In early 2021', 'OIG and the FBI')
add('formula', 'aff_p09', 9, 'Prior to sending this contract', 'executed in June')
add('doc1', 'aff_p13', 13, 'tomorrow or Wednesday', 'referring provider')
add('lab', 'aff_p06', 6, 'Artemis DNA TX', 'began billing Medicare')
add('cert', 'aff_p06', 6, 'As part of the enrollment process', 'false claims or submit claims')
add('necessary', 'aff_p05', 5, 'E. Diagnostic Laboratory', 'Medicare would not pay')
add('haha', 'aff_p10', 10, 'doctor did 25 LOL', 'get them competing')
add('bonus', 'aff_p10', 10, 'Will we get 2000', 'then 5000')
add('split35', 'aff_p08', 8, '35% of the amounts', 'portion of the 35%')
add('split2015', 'aff_p08', 8, 'Two sales representatives', 'additional 15%')
add('texts', 'aff_p10', 10, 'payments to the marketers were based on volume', 'then 5000')
add('banks', 'aff_p12', 12, 'From August 5, 2020', '$719,000')
add('vn', 'aff_p13', 13, 'advised that THAI was in', 'from Vietnam and has')
PAR = {
 'head': ["FBI “Most Wanted Fraudster” Returned to Houston to Face Charges in $142M Medicare Fraud Scheme", "Justice Department, Office of Public Affairs · Friday, December 4, 2026"],
 'lead': "Emylee Thai, 42, a former Houston-area laboratory owner and fugitive on the FBI’s Most Wanted Fraudsters List, has been returned to the Southern District of Texas to face federal charges. The charges include health care fraud conspiracy and kickback offenses tied to a $142 million Medicare fraud scheme involving genetic testing, as well as obstruction of justice.",
 'appear': "Thai arrived in Houston, Texas, after being removed from Vietnam. She is making her initial appearance before U.S. Magistrate Judge Jason B. Libby today. Thai remains detained.",
 'scheme': "According to the superseding indictment, Thai owned ApolloMDx, LLC, an independent clinical laboratory in Harris County, Texas. From approximately December 2019 through May 2022, Thai and others allegedly submitted about $142 million in false and fraudulent claims to Medicare for genetic testing that was medically unnecessary, induced by illegal kickbacks and bribes, and based on fabricated doctors’ orders. Medicare paid about $95 million on those claims.",
 'delete': "A separate indictment alleges that after Thai’s initial arrest in June 2022, she directed others to remotely delete all data from the devices that law enforcement seized, on the pretext that the devices had been lost abroad.",
 'flee': "Thai was initially released on pretrial conditions that included GPS location monitoring. As further alleged, she cut off her ankle monitor and fled the country on a private plane to Vietnam using a false identity. A federal arrest warrant was issued in December 2022.",
 'list': "Thai was on the FBI’s Most Wanted Fraudsters list, an initiative launched in June 2026 to locate and arrest fugitives accused of defrauding American taxpayers and victims. Thai is the 6th Most Wanted Fraudster brought back to face justice since the program began.",
 'charges': "Thai is charged with conspiracy to commit health care fraud, two counts of conspiracy to defraud the United States and pay and receive health care kickbacks, four counts of payment of health care kickbacks, and destruction and alteration of records in a federal investigation.",
 'max': "If convicted, Thai faces up to 20 years in federal prison for the destruction of records count, 10 years in prison for each health care fraud conspiracy and kickback count, and five years in prison for each kickback conspiracy count. A federal district court judge will determine any sentence after considering the U.S. Sentencing Guidelines and other statutory factors.",
}
fb = json.load(open(f'{SRC}/fbi_wanted.json'))['items'][0]
cau = [re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', p)).strip() for p in re.split(r'</p>', fb['caution'])]; cau = [c for c in cau if c]
PAR['fbi_head'] = ["FBI Most Wanted Fraudsters · EMYLEE THAI", "Reward text on the FBI page: " + fb['reward_text']]
PAR['fbi_a'] = cau[0]; PAR['fbi_b'] = cau[1]; PAR['fbi_c'] = cau[2]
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
            f = ft if (k.endswith('head') and i == 0) else fb_
            for ln in wrap(t, f, W - 240): d.text((120, y), ln, font=f, fill=(20, 24, 40)); y += int(f.size * 1.35)
            y += 20
        spans[k] = (y0 - 14, y - 10); y += 46
    H = y + 70; im = im.crop((0, 0, W, H)); im.save(f'{OUT}/{fn}.jpg', quality=92)
    for k, (a, b) in spans.items(): hl[k] = [fn, round(a / H, 4), round(b / H, 4)]
typeset(['head', 'lead', 'appear'], 'doj_a'); typeset(['scheme', 'delete'], 'doj_b'); typeset(['flee', 'list'], 'doj_c'); typeset(['charges', 'max'], 'doj_d')
typeset(['fbi_head', 'fbi_a'], 'fbi_a'); typeset(['fbi_b', 'fbi_c'], 'fbi_b')
# DOJ photo board
W = 1700; im = Image.new('RGB', (W, 1040), (243, 238, 227)); d = ImageDraw.Draw(im)
p = Image.open(f'{SRC}/thai_doj.jpg').convert('RGB'); sc = 880 / p.height; p = p.resize((int(p.width * sc), 880), Image.LANCZOS)
f2 = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf', 30)
im.paste(p, ((W - p.width) // 2, 110)); d.text((120, 40), 'Image of alleged fraudster, Emylee Thai, in FBI custody · U.S. Department of Justice, Dec. 4, 2026', font=f2, fill=(90, 70, 20))
im.save(f'{OUT}/photo_board.jpg', quality=92); hl['photo'] = ['photo_board', 0.08, 0.98]
json.dump(hl, open(os.path.join(HERE, 'hl.json'), 'w'), indent=1); print(json.dumps(hl))
