def _fx(t):
    for a, b in [("N-H-P-R", "NHPR"), ("A-D-P", "ADP"), ("F-B-I", "FBI"), ("I-D", "ID"), ("L-L-C N-U-F", "LLC NUF"), ("twenty twenty-six", "2026"), ("twenty twenty-five", "2025"), ("twenty twenty-four", "2024"), ("twenty twenty-three", "2023"), ("twenty twenty-two", "2022"), ("twenty twenty-seven", "2027"), ("twenty twenty-one", "2021"), ("twenty twenty", "2020"), ("twenty nineteen", "2019"), ("twenty sixteen", "2016"), ("one hundred seventy-five dollars", "$175"), ("thirty-one thousand, one hundred dollars", "$31,100"), ("two hundred thousand dollars", "$200,000"), ("thirty-one-year-old", "31-year-old"), ("eight thirty-four", "8:34"), ("eighteen hundred feet", "1,800 feet"), ("seventy miles", "70 miles"), ("thirty miles", "30 miles"), ("Thirty-four minutes", "34 minutes"), ("twelve months and one day", "12 months and one day"), ("twelve months and a day", "12 months and a day"), ("November four zero eight one two", "N40812"), ("nineteen seventy-three", "1973"), ("forty-one-minute", "41-minute"), ("thirty-one employees", "31 employees"), ("up to twenty years", "up to 20 years"), ("fourteen days", "14 days")]:
        t = t.replace(a, b)
    return t
lines = [tuple([l[0], l[1], l[2], (l[3] if l[3] else _fx(l[0])), l[4], l[5], l[6]]) for l in lines]
out = []
for say, kind, payload, show, tone, clips, at in lines:
    item = {"say": say, "tone": tone, "pause": 0.5}
    if show and show != say: item["show"] = show
    d = len(say.split()) / 2.55
    if kind == "CH":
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
    if 'show' in item:
        for _a, _b in (('Jabbawockeez', 'Jabba-wokeez'), ('Boutros', 'Boo-tros')): item['say'] = item['say'].replace(_a, _b)
    out.append(item)
json.dump({"label": "SWORN 038 · TIFFANY HENYARD, THE INDICTMENT", "lines": out}, sys.stdout, indent=1, ensure_ascii=False)
words = sum(len(l[0].split()) for l in lines); sys.stderr.write(f"lines {len(lines)} words {words} est {words/155:.1f} min\n")

