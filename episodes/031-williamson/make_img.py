#!/usr/bin/env python3
"""SWORN 031 — Dana Williamson. Documents: U.S. v. Williamson, 2:25-cr-00258-TLN (E.D. Cal.), Dkt 1 indictment (scan, OCR'd for highlight boxes);
re-typeset U.S. Attorney's Office E.D. Cal. releases (Nov 12, 2025; May 14, 2026; Dec 10, 2026).  usage: make_img.py <pagesdir with ind-NN.png at 150dpi from pdftoppm>"""
import json, os, re, subprocess, sys, csv, io
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, 'img'); os.makedirs(OUT, exist_ok=True)
PG = sys.argv[1]; hl = {}
def norm(s): return re.sub(r'[^a-z0-9]', '', s.lower())
def lines(n):
    t = subprocess.run(['tesseract', f'{PG}/ind-{n:02d}.png', '-', '--psm', '4', 'tsv'], capture_output=True, text=True).stdout
    rows = list(csv.DictReader(io.StringIO(t), delimiter='\t', quoting=csv.QUOTE_NONE)); H = max(int(r['top']) + int(r['height']) for r in rows if r['text'].strip())
    L = {}
    for r in rows:
        if r['text'].strip() and r['level'] == '5': L.setdefault((r['block_num'], r['par_num'], r['line_num']), []).append(r)
    out = []
    for k, ws in L.items():
        out.append((' '.join(w['text'] for w in ws), min(int(w['top']) for w in ws) / H, max(int(w['top']) + int(w['height']) for w in ws) / H))
    return sorted(out, key=lambda x: x[1])
def span(n, a, b):
    y0 = y1 = None
    for t, t0, t1 in lines(n):
        if y0 is None and norm(a) in norm(t): y0 = t0
        if y0 is not None and norm(b) in norm(t): y1 = t1; break
    assert y0 is not None and y1 is not None, (n, a, b, y0)
    return round(y0 - 0.006, 4), round(y1 + 0.006, 4)
def save(n, name):
    im = Image.open(f'{PG}/ind-{n:02d}.png').convert('RGB'); w, h = im.size; im = im.resize((1650, int(h * 1650 / w))); im.save(f'{OUT}/{name}.jpg', quality=90)
for n in (3, 5, 6, 9, 22, 23, 25): save(n, f'ind_p{n:02d}')
def add(k, img, p, a, b): hl[k] = [img] + list(span(p, a, b))
add('agreed', 'ind_p05', 5, 'McCluskie and WILLIAMSON agreed', 'make each month to benefit')
add('meet', 'ind_p05', 5, 'In or about February 2022', 'Chief of Staff to Public')
add('conduit', 'ind_p05', 5, 'Beginning in or about April 2022', 'McCluskie controlled')
add('noshow', 'ind_p05', 5, 'WILLIAMSON. In fact', 'once the paperwork')
hl['flow'] = ['ind_p06', 0.405, 0.585]
hl['backdate'] = ['ind_p22', 0.262, 0.332]
add('backdated2', 'ind_p22', 22, 'Campbell then instructed', 'executed in 2019')
add('pickup', 'ind_p22', 22, 'On or about July 31, 2024, WILLIAMSON and Campbell', 'did.')
add('chanel', 'ind_p23', 23, 'The false business deductions', 'luxury hotel stay')
add('dormant', 'ind_p03', 3, 'As a state elected official', 'dormant')
add('purpose', 'ind_p03', 3, 'Law Firm 1 was a California', 'was led by')
PAR = {
 'sent_head': ["California Political Consultant and Former Public Official Sentenced to 2 Years in Prison for Conspiracy to Commit Fraud, Filing a False Tax Return, and Making False Statements", "U.S. Attorney’s Office, Eastern District of California · Thursday, December 10, 2026"],
 'sent': "Political consultant Dana Williamson, 53, of Carmichael, was sentenced today by Chief U.S. District Judge Troy L. Nunley to 2 years in prison and ordered to pay $225,000 to the victim of Count 1 and $504,523 to the Internal Revenue Service, for a total of $729,523 in restitution, for conspiracy to commit bank fraud and wire fraud, subscribing to a false tax return, and making false statements to a federal agent.",
 'conduit_r': "Williamson and her co-conspirators Greg Campbell, 52, of Davis, and Sean McCluskie, 57, of Davis, orchestrated a $225,000 theft from the dormant campaign accounts of a public official for the immediate benefit of McCluskie, then the official’s chief-of-staff, who wanted more money to support his bicoastal residences and expenses.",
 'meeting': "In July 2024, Williamson met with co-conspirators near the State Capitol to discuss steps to wind down the operation and reduce the likelihood that it would be discovered. The FBI recorded the meeting.",
 'taxes': "For tax years 2021 to 2023, Williamson claimed a total of approximately $1,718,277 million in business deductions for what were actually personal and nondeductible expenditures, such as food delivery services, luxury vacations to Mexico (twice) and Santa Barbara, private jet travel, purported wages for family members, home goods, veterinary services, landscaping services, and other nondeductible personal expenses.",
 'ind_head': ["California Political Consultant and Former Public Official Charged with Conspiracy to Commit Fraud and Obstruct Justice, False Statements, and Tax Crimes", "U.S. Attorney’s Office, Eastern District of California · Wednesday, November 12, 2025"],
 'ind23': "Political consultant Dana Williamson, 53, of Carmichael, was charged by a federal grand jury with conspiracy to commit bank and wire fraud, bank fraud, wire fraud, conspiracy to defraud the United States and obstruct justice, subscribing to false tax returns, and making false statements, U.S. Attorney Eric Grant announced. The 23-count indictment was unsealed following Williamson’s arrest this morning.",
 'presume': "The charges are only allegations; the defendant is presumed innocent until and unless proven guilty beyond a reasonable doubt.",
 'plea_head': ["California Political Consultant and Former Public Official Pleads Guilty to Conspiracy to Commit Fraud, Filing a False Tax Return, and Making False Statements", "U.S. Attorney’s Office, Eastern District of California · Thursday, May 14, 2026"],
 'plea': "Political consultant Dana Williamson, 53, of Carmichael, pleaded guilty today to conspiracy to commit bank fraud and wire fraud, subscribing to a false tax return, and making false statements to a federal agent, U.S. Attorney Eric Grant announced.",
 'cosent': "On Dec. 4, 2025, Campbell pleaded guilty to one count of conspiracy to commit bank and wire fraud, and one count of conspiracy to defraud the United States and to commit offenses against the United States. On Nov. 20, 2025, McCluskie pleaded guilty to one count of conspiracy to commit bank fraud and wire fraud. A date for sentencing for McCluskie is set for April 22, 2027, before Chief U.S. District Judge Troy L. Nunley. Campbell’s case is set for status of sentencing on December 17, 2026.",
}
def typeset(keys, fn):
    W = 1700; im = Image.new('RGB', (W, 4600), (243, 238, 227)); d = ImageDraw.Draw(im)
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
typeset(['sent_head', 'sent'], 'doj_a'); typeset(['conduit_r', 'meeting'], 'doj_b'); typeset(['taxes'], 'doj_c')
typeset(['ind_head', 'ind23', 'presume'], 'doj_d'); typeset(['plea_head', 'plea', 'cosent'], 'doj_e')
json.dump(hl, open(os.path.join(HERE, 'hl.json'), 'w'), indent=1); print(json.dumps(hl))
