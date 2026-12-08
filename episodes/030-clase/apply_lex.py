#!/usr/bin/env python3
"""Phonetic respellings for the narrator. Real spelling stays in `show`. Run after make_spec/make_shorts."""
import json, glob
LEX = [("Clase","Clah-seh"),("Emmanuel","Eh-man-yoo-el"),("Ortiz","Or-teez"),("Matsumoto","Mat-soo-moh-toh"),("Nocella","No-chel-uh"),("Silverberg","Silver-burg"),("Geddes","Geh-deez"),("Ferrara","Feh-rah-rah"),("Pena","Pay-nyah"),("Enoc","Eh-nock"),("Vasquez","Vahs-kez"),("Ohtani","Oh-tah-nee"),("Citi Field","Citty Field"),("DraftKings","Draft Kings"),("Sherman","Sherman"),("Rivera","Ree-veh-rah"),("Mariners","Mariners")]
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
