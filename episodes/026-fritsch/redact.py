#!/usr/bin/env python3
"""Black out private-victim / surety / uncharged-person names and the SSN fragment on the document images (run after make_img.py)."""
import subprocess, re, os, sys
from PIL import Image, ImageDraw
R = sys.argv[1]; HERE = os.path.dirname(os.path.abspath(__file__))
NAMES = {"guy", "danny", "mann", "ian", "harrington", "salida", "montgomery", "marc", "teresa", "stocker", "lisa", "sorenson", "bester", "pollack", "mohaupt", "weist", "manera", "lucinda", "jayco", "mederos", "george", "gavin", "o’reilly", "o'reilly", "guy’s", "guy's", "guy-related", "clarrence", "ag"}
for f in sorted(os.listdir(f"{HERE}/img")):
    m = re.match(r"d(\d+)_p(\d+)\.jpg", f)
    if not m: continue
    d, pn = m.group(1), int(m.group(2)); pdf = f"{R}/gov.uscourts.cacd.686892.{d}.0.pdf"
    xml = subprocess.run(["pdftotext", "-bbox", "-f", str(pn), "-l", str(pn), pdf, "-"], capture_output=True, text=True).stdout
    pg = re.search(r'<page width="([\d.]+)" height="([\d.]+)">', xml); W, H = float(pg.group(1)), float(pg.group(2))
    im = Image.open(f"{HERE}/img/{f}").convert("RGB"); w, h = im.size; dr = ImageDraw.Draw(im); n = 0
    ws = re.findall(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">([^<]*)</word>', xml)
    for a, b, c, dd, t in ws:
        tt = re.sub(r"[^a-z’']", "", t.lower())
        ssn = d == "573" and "Social" in t
        if tt in NAMES or tt.startswith('guy') or ssn:
            x0, x1 = float(a) / W * w - 3, float(c) / W * w + 3
            y0 = (float(b) / H - 0.05) / 0.90 * h - 2; y1 = (float(dd) / H - 0.05) / 0.90 * h + 2
            if ssn: x0, x1 = x0, w * 0.97   # whole "Social Security No. ..." line to the right
            dr.rectangle((x0, y0, x1, y1), fill=(0, 0, 0)); n += 1
    im.save(f"{HERE}/img/{f}", quality=90); print(f, "redacted", n)
