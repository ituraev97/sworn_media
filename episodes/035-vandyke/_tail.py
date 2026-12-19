def _fx(t):
    for a, b in [("N-B-A", "NBA"), ("F-B-I", "FBI"), ("L-A Magazine", "L.A. Magazine"), ("twenty twenty-three", "2023"), ("twenty twenty-four", "2024"), ("twenty twenty-five", "2025"), ("twenty twenty-six", "2026"), ("twenty twenty-seven", "2027"), ("twenty sixteen", "2016"), ("nearly sixty million dollars", "nearly $60 million"), ("forty-two million dollar", "$42 million"), ("three hundred nineteen", "319"), ("sixteen points", "16 points"), ("sixteen points", "16 points"), ("a hundred thousand dollar", "a $100,000"), ("two hundred thousand dollars", "$200,000"), ("twenty-five thousand dollar", "$25,000"), ("twenty-four to thirty months", "24 to 30 months"), ("thirty-three months", "33 months"), ("twenty years", "20 years"), ("five years", "5 years"), ("one forty-four", "1:44"), ("seven thirty", "7:30"), ("two thirty", "2:30"), ("forty-eight hours", "48 hours"), ("eighty-three", "83"), ("thirty dollars", "$30"), ("eleven pages", "11 pages")]:
        t = t.replace(a, b)
    return t
lines = [tuple([l[0], l[1], l[2], (l[3] if l[3] else _fx(l[0])), l[4], l[5], l[6]]) for l in lines]
out = []
for say, kind, payload, show, tone, clips, at in lines:
    item = {"say": say, "tone": tone, "pause": 0.5}
    if show and show != say: item["show"] = show
    d = len(say.split()) / 2.55
    if kind == "CH":   # chapter line = footage (variety), the chapter title sits in the label of a footage shot; card first
        item = {"say": "Chapter " + {"I":"one","II":"two","III":"three","IV":"four","V":"five","VI":"six"}[payload["n"]] + ". " + say + ".", "tone": "normal", "pause": 0.5, "show": f"Chapter {payload['n']}. {say}"}
        nm = nx(clips[0], 1)
        item["scene"] = clipscene(nm[0], 3.0)
        item["scene"]["label"] = f"CHAPTER {payload['n']} · {say.upper()} · " + LABEL[nm[0]].replace("Source: ", "")
    elif kind == "G":
        item["scene"] = payload
        if clips:
            pl, k = clips; cl = nx(pl, k); seg = max(2.5, d * (1 - at) / len(cl))
            item["cuts"] = [{"at": round(at + (1 - at) * q / len(cl), 3), "scene": clipscene(cl[q], seg)} for q in range(len(cl))]
    else:
        pl, nmax = payload
        n = max(1, min(nmax, -(-int(d * 10) // 55))); names = nx(pl, n); seg = d / n
        item["scene"] = clipscene(names[0], seg)
        if n > 1: item["cuts"] = [{"at": round(q / n, 3), "scene": clipscene(names[q], seg)} for q in range(1, n)]
    out.append(item)
json.dump({"label": "SWORN 032 · MALIK BEASLEY, THE GATEKEEPER", "lines": out}, sys.stdout, indent=1, ensure_ascii=False)
words = sum(len(l[0].split()) for l in lines); sys.stderr.write(f"lines {len(lines)} words {words} est {words/155:.1f} min\n")
