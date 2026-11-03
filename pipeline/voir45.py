#!/usr/bin/env python3
import json, os, sys
ICI = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(ICI,"dossier45.json")))
score = sys.argv[1] if len(sys.argv)>1 else "5"
a = int(sys.argv[2]) if len(sys.argv)>2 else 0
b = int(sys.argv[3]) if len(sys.argv)>3 else 999
sel = [x for x in d if x["score"]==score and not x["coul"] and x["scrape"]][a:b]
for o in sel:
    print("="*100)
    print(f"[{o['score']}] {o['nom']}   | {o['comp']} | {o['loc']} | {o['exp']} / {o['sec']} | rel={o['rel']} | met={o['met']}")
    print(f"    lkd: {o['lkd']}")
    if o['notes']: print(f"    NOTES: {o['notes']}")
    s = o['scrape']
    if not s: print("    (pas de scrape)"); continue
    print(f"    HEADLINE: {s['headline']}")
    print(f"    LIEU: {s['loc']}  | followers: {s['followers']}")
    if s['about']: print(f"    ABOUT: {s['about'][:900]}")
    for e in s['exp']:
        print(f"      * {e['poste']} @ {e['boite']} ({e['duree']})")
        if e['desc']: print(f"        {e['desc'][:220]}")
    if s['edu']: print(f"    EDU: {' | '.join(s['edu'])}")
print(f"\n---- {len(sel)} fiches ----")
