#!/usr/bin/env python3
"""SWORN 026 — Fritsch / StarClub (C.D. Cal. 2:17-cr-00520-DSF). Documents = RECAP mirror on archive.org (gov.uscourts.cacd.686892), U.S. court records.
usage: make_img.py <recapdir>   (dir with gov.uscourts.cacd.686892.<n>.0.pdf)  -> img/*.jpg + hl.json  (hl[key] = [img, y0, y1] page fractions)"""
import subprocess, os, json, re, sys
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, 'img'); os.makedirs(OUT, exist_ok=True)
R = sys.argv[1]; P = 'gov.uscourts.cacd.686892.%s.0.pdf'
def norm(t): return re.sub(r'[^a-z0-9$]', '', t.lower().replace('’', "'"))
def words(pdf):
    xml = subprocess.run(['pdftotext', '-bbox', pdf, '-'], capture_output=True, text=True).stdout
    pages = []
    for pg in re.findall(r'<page width="([\d.]+)" height="([\d.]+)">(.*?)</page>', xml, re.S):
        H = float(pg[1])
        pages.append([(float(b) / H, float(d) / H, t, float(a) / float(pg[0])) for a, b, c, d, t in re.findall(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">([^<]*)</word>', pg[2])])
    return pages
def find(ws, start, end):
    # words sorted by (line y, x) so left margin line numbers do not break phrases
    ws = sorted([w for w in ws if w[3] > 0.1], key=lambda w: (round(w[0], 3), w[3]))
    toks = [norm(w[2]) for w in ws]; jt = ''.join(toks); starts = [0]
    for t in toks: starts.append(starts[-1] + len(t))
    js, je = norm(start), norm(end); i0 = jt.find(js)
    while i0 >= 0:
        j0 = jt.find(je, i0)
        if j0 >= 0:
            a = max(k for k in range(len(toks)) if starts[k] <= i0); b = max(k for k in range(len(toks)) if starts[k] < j0 + len(je))
            seg = ws[a:b + 1]; return (round(min(w[0] for w in seg) - 0.004, 4), round(max(w[1] for w in seg) + 0.004, 4))
        i0 = jt.find(js, i0 + 1)
    return None
# key: (doc, start phrase, end phrase)
PH = {
 'door':   (603, 'door is unlocked', 'not here'),
 'abund':  (603, 'There is abundant evidence in the record', 'Mexico and then to Munich, Germany'),
 'months': (573, 'committed to the custody of the Bureau of Prisons', '180 months on Count 1 of the Indictment'),
 'rest':   (576, 'restitution in the total amount of', '$26,806,901.30'),
 'bond':   (657, 'Defendant is liable to the United States for the amount of the forfeited bail', '$7,439,129.07'),
 'piggy':  (552, 'piggy bank', 'July 2017'),
 'rolls':  (552, 'to purchase a $292,000 McLaren', 'Madame Musique'),
 'fled':   (552, 'after expressly promising this Court', 'evading capture'),
 'verdict':(524, 'a jury found defendant', 'guilty of Count One'),
 'acq':    (524, 'The jury acquitted defendant of Count Two', 'health condition'),
 'warrant':(536, 'No appearance is made by defendant', 'bench warrant'),
 'xfer':   (524, 'On December 16, 2022, defendant transferred title of the', 'Malibu Mansion to La Verne Rambla, LLC'),
 'undercov':(524, 'desperately trying to raise $25 million', 'posing as an investor'),
 'testimony': (552, 'The testimony of representatives of Yucaipa', 'and 2016'),
 'atlarge':(656, 'Defendant remains at large', 'has not opposed'),
}
hl = {}; docs = {}
for k, (d, a, b) in PH.items():
    pdf = os.path.join(R, P % d)
    if d not in docs: docs[d] = words(pdf)
    hit = None
    for pn, ws in enumerate(docs[d], 1):
        r = find(ws, a, b)
        if r: hit = (pn, r); break
    if not hit: print('NOT FOUND', k); continue
    pn, r = hit; name = f'd{d}_p{pn:02d}'
    if not os.path.exists(f'{OUT}/{name}.jpg'):
        subprocess.run(['pdftoppm', '-r', '150', '-jpeg', '-f', str(pn), '-l', str(pn), pdf, f'/tmp/f{d}_{pn}'], check=True)
        f = [x for x in os.listdir('/tmp') if x.startswith(f'f{d}_{pn}-')][0]
        im = Image.open('/tmp/' + f).convert('RGB'); w, h = im.size
        im = im.crop((0, int(h * 0.05), w, int(h * 0.95))); im.save(f'{OUT}/{name}.jpg', quality=90)
    y0 = max(0.0, (r[0] - 0.05) / 0.90); y1 = min(1.0, (r[1] - 0.05) / 0.90)
    hl[k] = [name, round(y0, 4), round(y1, 4)]
json.dump(hl, open(os.path.join(HERE, 'hl.json'), 'w'), indent=1); print(json.dumps(hl, indent=0))
