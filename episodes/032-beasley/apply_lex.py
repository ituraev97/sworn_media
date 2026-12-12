#!/usr/bin/env python3
"""Phonetic respellings for the narrator. Real spelling stays in `show`. Run after make_spec/make_shorts."""
import json, glob
LEX = [("Beasley","Beez-lee"),("Merkl","Mer-kul"),("Gorodetsky","Gore-oh-det-skee"),("Plascencia","Plah-sen-see-ah"),("Zamorano","Zah-mo-rah-no"),("Nocella","No-chel-ah"),("Barnacle","Bar-nuh-kul"),("Lichtman","Lick-tman"),("Farrell","Far-ul"),("Weintraub","Wine-trowb"),("Rozier","Roh-zee-ay"),("Billups","Bill-ups"),("Jontay","Jon-tay"),("Kaitlin","Kate-lin"),("Haney","Hay-nee"),("Cameo","Kam-ee-oh"),("Cleveland Cavaliers","Cleveland Cavaliers")]
def fix(l):
    s = l["say"]; t = s
    for a, b in LEX: t = t.replace(a, b)
    if t != s:
        l.setdefault("show", s); l["say"] = t
for f in ["episode.json"] + sorted(glob.glob("short*.json")):
    d = json.load(open(f))
    for l in d["lines"]: fix(l)
    json.dump(d, open(f, "w"), indent=1, ensure_ascii=False)
print("ok")
