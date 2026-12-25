#!/usr/bin/env python3
"""SWORN 038 — Henyard. Documents: indictment U.S. v. Henyard & Woods, No. 1:26-cr-00641 (N.D. Ill., filed Dec. 10, 2026; DOJ media 1477731) page crops
by paragraph; DOJ release Dec. 15, 2026 re-typeset. -> img/*.jpg + hl.json"""
import json, os, re, subprocess
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, 'img'); os.makedirs(OUT, exist_ok=True)
PG = '/home/claude/work/henyard'; PDF = f'{PG}/m1477731.pdf'; hl = {}
def words(p):
    x = subprocess.run(['pdftotext', '-bbox', '-f', str(p), '-l', str(p), PDF, '-'], capture_output=True, text=True).stdout
    pw = float(re.search(r'<page width="([\d.]+)" height="([\d.]+)"', x).group(1)); ph = float(re.search(r'<page width="([\d.]+)" height="([\d.]+)"', x).group(2))
    ws = [(float(a)/pw, float(b)/ph, float(c)/pw, float(d)/ph, t) for a, b, c, d, t in re.findall(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</word>', x)]
    return ws
CACHE = {}
def W(p):
    if p not in CACHE: CACHE[p] = words(p)
    return CACHE[p]
def para_y(p, n):
    """y (fraction) of the paragraph number 'n.' at the left margin of page p, or None"""
    for x0, y0, x1, y1, t in W(p):
        if t == f'{n}.' and x0 < 0.2 and y0 > 0.06: return y0
    return None
def png(p): return Image.open(f'{PG}/ip-{p:02d}.png').convert('RGB')
def crop_pages(parts):
    strips = []
    for p, y0, y1 in parts:
        im = png(p); w, h = im.size
        strips.append(im.crop((int(0.06*w), int(max(0, y0-0.008)*h), int(0.94*w), int(min(1, y1+0.008)*h))))
    return strips
def save(key, strips, name=None):
    Wd = strips[0].width; H = sum(s.height for s in strips) + 40*(len(strips)-1) + 120
    im = Image.new('RGB', (Wd, H), (243, 238, 227)); y = 60
    for s in strips: im.paste(s, (0, y)); y += s.height + 40
    sc = 1650/Wd; im = im.resize((1650, int(H*sc))); im.save(f'{OUT}/{key}.jpg', quality=90)
    hl[key] = [key, round(50/H, 4), round(1-50/H, 4)]
def para(key, p, n, n_end=None):
    """paragraph n on page p through the start of n_end (default n+1), continuing on the next page if needed"""
    n_end = n_end or n+1
    y0 = para_y(p, n); assert y0 is not None, (key, p, n)
    y1 = para_y(p, n_end)
    if y1 is not None and y1 > y0: return save(key, crop_pages([(p, y0, y1-0.004)]))
    # continues on next page
    y1b = para_y(p+1, n_end); assert y1b is not None, (key, p+1, n_end)
    return save(key, crop_pages([(p, y0, 0.895), (p+1, 0.075, y1b-0.004)]))
def rect(key, p, y0, y1): save(key, crop_pages([(p, y0, y1)]))
# --- paragraph crops (page numbers from the PDF footer)
_im=png(1); _w,_h=_im.size; save('i_cap',[_im.crop((int(0.03*_w),int(0.045*_h),int(0.99*_w),int(0.50*_h)))])
rect('i_def', 2, 0.065, 0.41)            # c. HENYARD ... d. WOODS (set after viewing)
def sub(key, p, first_words, last_words, pad=0.004):
    ws=W(p); n=len(first_words)
    def find(seq, endof=False):
        for i in range(len(ws)-len(seq)+1):
            if [w[4] for w in ws[i:i+len(seq)]]==seq: return (ws[i+len(seq)-1][3] if endof else ws[i][1])
    y0=find(first_words); y1=find(last_words, True); assert y0 and y1, (key, y0, y1)
    save(key, crop_pages([(p, y0-pad, y1+pad)]))
sub('i_ids', 3, ['g.','Individual','B','provided'], ['collectively','as','the','“Glam'] if False else ['Squad.”'])
sub('i_tix', 19, ['c.','On','or','about','May','22,'], ['Credit','Card','1,','for','a','total','cost','of','approximately','$607.'])
para('i_suv', 16, 30)
para('i_means', 8, 3)                   # overview: four means
para('i_perdiem', 9, 6)
para('i_photos', 12, 17)
para('i_vegas14', 11, 14)
para('i_vegas15', 12, 15)
para('i_vehicle', 16, 31)
para('i_glam', 17, 33)
para('i_hair', 17, 35)
para('i_found', 18, 39)
para('i_conf', 14, 25)
para('i_search', 15, 26)
para('i_concl', 18, 40)
# --- DOJ release re-typeset
PAR = {
 'r_h': ["Former Mayor of Dolton, Ill. Indicted on Federal Charges for Allegedly Embezzling Government Funds for Personal Use", "U.S. Attorney\u2019s Office, Northern District of Illinois \u00b7 December 15, 2026"],
 'r_b': "TIFFANY HENYARD, who served as Mayor of Dolton, Ill. and Supervisor of Thornton Township, Ill., has been indicted on federal criminal charges for allegedly embezzling government funds for her personal benefit.",
 'r_t': "The indictment charges Henyard, 43, and Woods, 48, both of Atlanta, Ga., with conspiracy and theft of government funds. A separate indictment charges Woods with tax offenses for allegedly attempting to evade tax obligations, failing to file tax returns, and filing false returns.",
 'r_q': "\u201cPublic funds exist to serve the people, not to enrich those entrusted to manage them,\u201d said U.S. Attorney Boutros.",
 'r_c': "The public is reminded that an indictment is not evidence of guilt.  The defendants are presumed innocent and entitled to a fair trial at which the government has the burden of proving guilt beyond a reasonable doubt.",
 'r_k': "\u201cTiffany Henyard brazenly helped herself to public funds, treating the taxpayers\u2019 money as her own,\u201d said IRS-CI Acting SAC Kuszynski.",
}
def typeset(keys, fn):
    Wd = 1700; im = Image.new('RGB', (Wd, 5200), (243, 238, 227)); d = ImageDraw.Draw(im)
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
            for ln in wrap(t, f, Wd - 240): d.text((120, y), ln, font=f, fill=col); y += int(f.size * 1.35)
            y += 20
        spans[k] = (y0 - 14, y - 10); y += 46
    H = y + 70; im = im.crop((0, 0, Wd, H)); im.save(f'{OUT}/{fn}.jpg', quality=92)
    for k, (a, b) in spans.items(): hl[k] = [fn, round(a/H, 4), round(b/H, 4)]
typeset(['r_h', 'r_b', 'r_t', 'r_q', 'r_k', 'r_c'], 'doj_release')
json.dump(hl, open(os.path.join(HERE, 'hl.json'), 'w'), indent=1); print(len(hl), 'keys')
