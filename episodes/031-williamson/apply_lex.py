#!/usr/bin/env python3
"""Phonetic respellings for the narrator. Real spelling stays in `show`. Run after make_spec/make_shorts."""
import json, glob
LEX = [("Nunley","Nun-lee"),("McCluskie","Muh-Kluss-key"),("Becerra","Beh-sair-ah"),("Carmichael","Car-my-kul"),("Carswell","Karz-well"),("KMPH","K-M-P-H"),("CalMatters","Cal-Matters"),("Newsom","New-sum")]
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
