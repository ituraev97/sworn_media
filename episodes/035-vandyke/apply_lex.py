#!/usr/bin/env python3
"""Phonetic respellings for the narrator. Real spelling stays in `show`."""
import json, glob
LEX = [("Maduro","Mah-doo-roh"),("Van Dyke","Van Dike"),("Garnett","Gar-net"),("Geragos","Jeh-ray-gose"),("Intrater","In-tray-ter"),("Finkel","Fink-ul"),("Buckley","Buck-lee"),("Iwo Jima","Ee-woe Jee-muh"),("Polymarket","Polly-market"),("Caracas","Kuh-rah-kus"),("Chiuchiolo","Kyoo-kee-oh-low"),("Skadden","Skad-en"),("Blockratize","Block-rah-tize"),("USDC","U S D C")]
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
