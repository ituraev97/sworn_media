#!/usr/bin/env python3
"""SWORN 035 — Gannon Van Dyke. Documents: S.D.N.Y. indictment pages (pdftoppm 150 dpi, crops), re-typeset DOJ releases (Apr 23, 2026; Dec 18, 2026). -> img/*.jpg + hl.json"""
import json, os, subprocess
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, 'img'); os.makedirs(OUT, exist_ok=True)
PG = '/home/claude/work/035/pages'; LN = json.load(open(f'{PG}/lines.json')); hl = {}
def page(p): return Image.open(f'{PG}/ind-{p:02d}.png').convert('RGB')
def lines(p, a, b): return [(t, y0, y1) for t, y0, y1 in LN[str(p)] if a <= y0 <= b]
def crop(key, parts):
    """parts = [(page, y0, y1)] stacked vertically; hl = whole stack."""
    strips = []
    for p, y0, y1 in parts:
        im = page(p); w, h = im.size; strips.append(im.crop((int(0.06 * w), int((y0 - 0.012) * h), int(0.94 * w), int((y1 + 0.012) * h))))
    W = strips[0].width; H = sum(s.height for s in strips) + 40 * (len(strips) - 1) + 2 * 60
    im = Image.new('RGB', (W, H), (243, 238, 227)); y = 60
    for s in strips: im.paste(s, (0, y)); y += s.height + 40
    sc = 1650 / W; im = im.resize((1650, int(H * sc))); im.save(f'{OUT}/{key}.jpg', quality=90)
    hl[key] = [key, round(50 / H, 4), round(1 - 50 / H, 4)]
crop('ind_p2', [(1, 0.756, 0.88)])
crop('ind_nda', [(2, 0.572, 0.835)])
crop('ind_p5', [(5, 0.222, 0.38)])
crop('ind_vault', [(8, 0.495, 0.752)])
crop('ind_ai', [(3, 0.222, 0.488)])
crop('ind_ship', [(7, 0.575, 0.805)])
crop('ind_c4', [(12, 0.088, 0.60)])
crop('ind_del', [(8, 0.768, 0.892), (9, 0.088, 0.21)])
FN = "[1] As the introductory phrase signifies, the entirety of the text of the Indictment and the description of the Indictment set forth herein constitute only allegations and every fact described should be treated as an allegation."
APR_H = ["U.S. Soldier Charged With Using Classified Information To Profit From Prediction Market Bets", "U.S. Attorney's Office, Southern District of New York · Thursday, April 23, 2026"]
PAR = {
 'apr_ops_h': APR_H, 'apr_ops': "As alleged in the Indictment unsealed today in Manhattan federal court:[1]  VAN DYKE has been an active-duty soldier in the U.S. Army, stationed at Fort Bragg, a military base located in Fayetteville, North Carolina.  In connection with his work, VAN DYKE signed nondisclosure agreements in which he promised to “never divulge, publish, or reveal by writing, words, conduct, or otherwise . . . any classified or sensitive information” relating to military operations.  Starting around December 8, 2025, and continuing through at least January 6, 2026, VAN DYKE was involved in the planning and execution of Operation Absolute Resolve, a military operation to capture Maduro, and had access to sensitive, nonpublic, classified information about that operation.", 'apr_fn': FN,
 'apr_bets_h': APR_H, 'apr_bets': "As alleged, on or about December 26, 2025, VAN DYKE created a Polymarket account, funded it, and began trading on Maduro- and Venezuela-related markets.  In total, VAN DYKE made approximately 13 bets from December 27, 2025, through the evening of January 2, 2026.  Those bets all took the “YES” position on “U.S. Forces in Venezuela . . . by January 31, 2026”; “Maduro out by . . . January 31, 2026”; “Will the U.S. invade Venezuela by . . . January 31,”; or “Trump invokes War Powers against Venezuela by . . . January 31.”  VAN DYKE bet a total of approximately $33,034 on those outcomes while in possession of classified nonpublic information about Operation Absolute Resolve.",
 'apr_counts_h': APR_H, 'apr_counts': "VAN DYKE, 38, of Fayetteville, North Carolina, is charged with three counts of violating the Commodity Exchange Act, each of which carries a maximum sentence of 10 years in prison; one count of wire fraud, which carries a maximum sentence of 20 years in prison; and one count of an unlawful monetary transaction, which carries a maximum sentence of 10 years in prison.", 'apr_counts2': "The maximum potential sentences in this case are prescribed by Congress and provided here for informational purposes only, as any sentencing of the defendant will be determined by the judge.",
 'dec_h': ["Statement Of Deputy U.S. Attorney Sean S. Buckley On The Conviction Of Gannon Ken Van Dyke", "U.S. Attorney's Office, Southern District of New York · Friday, December 18, 2026"],
 'dec_stmt': "“The defendant abused a position of trust, misappropriated sensitive government information, and used it to enrich himself on a prediction market while counterparties traded at a disadvantage. The integrity of our markets depends on a level playing field, and those who exploit classified government information for personal gain undermine that principle. Today’s jury verdict makes clear that government employees who misuse sensitive and classified information for personal gain will be held criminally accountable.”",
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
            f = ft if (k.endswith('_h') and i == 0) else (fs if k.endswith('_fn') or k == 'apr_fn' else fb_)
            col = (20, 24, 40) if f is not fs else (70, 70, 80)
            for ln in wrap(t, f, W - 240): d.text((120, y), ln, font=f, fill=col); y += int(f.size * 1.35)
            y += 20
        spans[k] = (y0 - 14, y - 10); y += 46
    H = y + 70; im = im.crop((0, 0, W, H)); im.save(f'{OUT}/{fn}.jpg', quality=92)
    for k, (a, b) in spans.items(): hl[k] = [fn, round(a / H, 4), round(b / H, 4)]
typeset(['apr_ops_h', 'apr_ops', 'apr_fn'], 'doj_ops'); typeset(['apr_bets_h', 'apr_bets', 'apr_fn'], 'doj_bets'); typeset(['apr_counts_h', 'apr_counts', 'apr_counts2'], 'doj_counts'); typeset(['dec_h', 'dec_stmt'], 'doj_dec')
# map the body keys the script uses
hl['apr_ops'] = hl['apr_ops']; hl['apr_bets'] = hl['apr_bets']; hl['apr_counts'] = [hl['apr_counts'][0], hl['apr_counts'][1], hl['apr_counts2'][2]]
json.dump(hl, open(os.path.join(HERE, 'hl.json'), 'w'), indent=1); print(json.dumps(hl))
