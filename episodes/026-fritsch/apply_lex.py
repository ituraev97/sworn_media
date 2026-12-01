#!/usr/bin/env python3
"""Phonetic respellings for the narrator (voice_lexicon). Real spelling stays in `show` (captions). Run after make_spec/make_shorts."""
import json, re, glob
LEX = [("Bernhard","Bern-hart"),("Fritsch","Fritch"),("Yucaipa","Yoo-kay-puh"),("Los Mochis","Los Mo-chees"),("Sinaloa","Sin-uh-lo-uh"),("Weist","Wyst"),("Manera","Muh-nair-uh"),("Mastertek","Master-tek"),("Mastertec","Master-tek"),("StarClub","Star Club"),("Madame Musique","Madam Moo-zeek"),("Rambla Pacifico","Rahm-bluh Pah-see-fee-co")]
def fix(l):
    s = l["say"]; t = s
    for a, b in LEX: t = t.replace(a, b)
    if t != s:
        l.setdefault("show", s); l["say"] = t
for f in ["episode.json"] + sorted(glob.glob("short*.json")):
    d = json.load(open(f)); lines = d["lines"]
    for l in lines: fix(l)
    json.dump(d, open(f, "w"), indent=1, ensure_ascii=False)
print("ok")
