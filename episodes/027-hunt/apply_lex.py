#!/usr/bin/env python3
"""Phonetic respellings for the narrator. Real spelling stays in `show`. Run after make_spec/make_shorts."""
import json, glob
LEX = [("Capito","Cap-ih-toe"),("Kanawha","Kuh-naw"),("Caudill","Caw-dill"),("Morrisey","Morris-ee"),("Hanshaw","Han-shaw"),("Hoffmann","Hoff-man"),("Tinsley","Tins-lee"),("Holstein","Hole-stine"),("Pushkin","Push-kin")]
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
