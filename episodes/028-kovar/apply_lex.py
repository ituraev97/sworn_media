#!/usr/bin/env python3
"""Phonetic respellings for the narrator. Real spelling stays in `show`. Run after make_spec/make_shorts."""
import json, glob
LEX = [("Kovar","Koh-var"),("Chattah","Chuh-tah"),("Delzotto","Del-zot-oh"),("Allianz","Al-ee-ants"),("Dorsey","Dor-see")]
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
