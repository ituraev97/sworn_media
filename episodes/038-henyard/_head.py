#!/usr/bin/env python3
"""Episode 038 — Tiffany Henyard, ex-Dolton mayor: indicted (unsealed Dec 15, 2026, N.D. Ill., Judge Jenkins).
usage: make_spec.py <workdir> > episode.json  (needs <workdir>/footage/*.mp4 for real clips)
A line = (say, kind, payload, show, tone, clips, at): "G" graphic scene (optional clips -> cutaways), "C" list of clip names cut into <= ~8 s shots."""
import json, os, sys, subprocess, datetime
HERE = os.path.dirname(os.path.abspath(__file__)); W = sys.argv[1]
HL = json.load(open(os.path.join(HERE, "hl.json")))
POOLJ = [c for f in "abcd" for c in json.load(open(os.path.join(HERE, f"footage_pool_{f}.json")))]
SKIP = set(json.load(open(os.path.join(HERE, "skip.json")))) if os.path.exists(os.path.join(HERE, "skip.json")) else set()
GROUPS = ("ARREST", "MAYOR", "PROBE", "GEORGIA", "FREEMAN")
SI = "Indictment, U.S. v. Henyard & Woods, N.D. Ill. 1:26-cr-00641 (filed Dec. 10, 2026)"
SV = "U.S. Attorney's Office, N.D. Ill., release, Dec. 15, 2026"
SJ = SV
def doc(key, kicker, title, src, pan=None):
    img, a, b = HL[key]
    if pan is None:
        c = a + (b - a) / 2; pan = [max(0.0, round(c - 0.22, 3)), max(0.0, round(c - 0.16, 3))]
    return dict(type="doc", img=f"img/{img}.jpg", pan=pan, hl=[0.0, a, 1.0, round(b - a, 4)], kicker=kicker, title=title, src=src)
LABEL = {}; PLAN = {}; GROUP = {}
def fmt(d):
    dt = datetime.date.fromisoformat(d); return dt.strftime("%b ") + str(dt.day) + dt.strftime(", %Y")
_t = lambda s: int(s.split(":")[0]) * 60 + int(s.split(":")[1])
for c in POOLJ:
    LABEL[c["name"]] = f"Source: {c['outlet']} · video posted {fmt(c['date'])}"
    PLAN[c["name"]] = _t(c["end"]) - _t(c["start"])
    GROUP[c["name"]] = c["grp"]
def clen(n):
    p = f"{W}/footage/{n}.mp4"
    if not os.path.exists(p): return float(PLAN[n])
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True)
    return float(r.stdout.strip() or 0)
def has_video(n):
    p = f"{W}/footage/{n}.mp4"
    if not os.path.isdir(f"{W}/footage") or not os.listdir(f"{W}/footage"): return True
    if not os.path.exists(p): return False
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=codec_name", "-of", "csv=p=0", p], capture_output=True, text=True)
    return bool(r.stdout.strip())
CL = {}; ptr = {}
def take(n, d):
    if n not in CL: CL[n] = clen(n); ptr[n] = 0.0
    a = ptr[n]
    if a + d > CL[n] - 0.2: a = max(0.0, CL[n] - 0.2 - d)
    ptr[n] = a + d + 0.5
    return round(a, 2)
def clipscene(n, d): return {"type": "clip", "file": f"footage/{n}.mp4", "from": take(n, d + 0.6), "label": LABEL[n]}
def ok(n): return n not in SKIP and has_video(n)
def mkpool(g):
    names = [c["name"] for c in POOLJ if GROUP[c["name"]] == g and ok(c["name"])]
    byw = {}
    for n in names: byw.setdefault(int(n.rsplit("_", 1)[1]), []).append(n)
    out = []
    for w in sorted(byw): out += byw[w]
    return out
POOLS = {k: mkpool(k) for k in GROUPS}
def cap(n):
    if n not in CL: CL[n] = clen(n); ptr[n] = 0.0
    return CL[n] - ptr[n] - 0.2
SRCUSE = {}
def nx(k, n):
    # least-used source first (max variety), preferring pool k; never wrap a clip to 0.0
    r = []
    for _ in range(n):
        best = None
        for pk in ([k] if k in ('FREEMAN', 'GEORGIA') else [k] + [x for x in GROUPS if x != k and x not in ('FREEMAN', 'GEORGIA')]):
            for nm in POOLS[pk]:
                if nm in r or cap(nm) < 5.0: continue
                u = SRCUSE.get(nm.rsplit("_", 1)[0], 0) + (0 if pk == k else 0.5) + (4 if ptr.get(nm, 0) > 0 else 0)
                if best is None or u < best[0]: best = (u, nm)
        if best:
            r.append(best[1]); SRCUSE[best[1].rsplit("_", 1)[0]] = SRCUSE.get(best[1].rsplit("_", 1)[0], 0) + 1
    return r
def L(say, kind, payload, show=None, tone="normal", clips=None, at=0.5): return (say, kind, payload, show, tone, clips, at)
C = lambda say, pool, n=6, show=None, tone="normal": L(say, "C", (pool, n), show, tone)
G = lambda say, scene, show=None, tone="normal", clips=None, at=0.5: L(say, "G", scene, show, tone, clips, at)
CH = lambda n, t, pool="SEARCH": L(t, "CH", dict(type="chapter", n=n, title=t), None, "normal", (pool,))
