#!/usr/bin/env python3
"""
Compare deux instantanes de la base Pro Network et sort ce qu'il y a a traiter.

L'instantane est produit par Claude via le MCP Notion (mode view, sans quota),
puis ecrit dans pipeline/instantane-courant.json au format :

    [{"id": "...", "nom": "...", "company": "...", "lkd": "...",
      "notes": "...", "score": "...", "location": "..."}, ...]

Usage :
    python3 pipeline/diff-instantane.py
    python3 pipeline/diff-instantane.py --promote   # remplace la reference par le courant
"""

import json
import os
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
REFERENCE = os.path.join(ICI, "instantane-reference.json")
COURANT = os.path.join(ICI, "instantane-courant.json")


def charger(chemin):
    if not os.path.exists(chemin):
        return {}
    with open(chemin, encoding="utf-8") as f:
        lignes = json.load(f)
    return {l["id"]: l for l in lignes}


def vide(valeur):
    return valeur is None or str(valeur).strip() in ("", "—", "/", "asked", "None")


def main():
    ref = charger(REFERENCE)
    cur = charger(COURANT)

    if not cur:
        print("Pas d'instantane courant. Claude doit d'abord ecrire "
              "pipeline/instantane-courant.json depuis Notion.")
        return 1

    if "--promote" in sys.argv:
        with open(COURANT, encoding="utf-8") as f:
            contenu = f.read()
        with open(REFERENCE, "w", encoding="utf-8") as f:
            f.write(contenu)
        print(f"Reference mise a jour, {len(cur)} lignes.")
        return 0

    nouvelles = [l for i, l in cur.items() if i not in ref]
    supprimees = [l for i, l in ref.items() if i not in cur]

    incompletes = []
    for i, l in cur.items():
        manque = [champ for champ in ("company", "lkd", "notes")
                  if vide(l.get(champ))]
        if manque:
            incompletes.append((l, manque))

    sans_score = [l for l in cur.values() if vide(l.get("score"))]

    print(f"Base : {len(cur)} lignes (reference : {len(ref)})\n")

    if nouvelles:
        print(f"NOUVELLES ({len(nouvelles)}) : a enrichir en priorite")
        for l in sorted(nouvelles, key=lambda x: x.get("nom") or ""):
            print(f"  - {l.get('nom')}  [{l.get('company') or 'boite inconnue'}]"
                  f"  score={l.get('score') or 'VIDE, a demander'}")
        print()

    if supprimees:
        print(f"DISPARUES ({len(supprimees)})")
        for l in sorted(supprimees, key=lambda x: x.get("nom") or ""):
            print(f"  - {l.get('nom')}")
        print()

    if sans_score:
        print(f"SANS SCORE ({len(sans_score)}) : notifier le proprietaire avant de creuser")
        for l in sorted(sans_score, key=lambda x: x.get("nom") or "")[:20]:
            print(f"  - {l.get('nom')}")
        if len(sans_score) > 20:
            print(f"  ... et {len(sans_score) - 20} autres")
        print()

    if incompletes:
        print(f"INCOMPLETES ({len(incompletes)}) : par score decroissant")
        def cle(item):
            s = item[0].get("score")
            return -(int(s) if s and str(s).isdigit() else 0)
        for l, manque in sorted(incompletes, key=cle)[:40]:
            print(f"  - [{l.get('score') or '-'}] {l.get('nom')}"
                  f"  manque : {', '.join(manque)}")
        if len(incompletes) > 40:
            print(f"  ... et {len(incompletes) - 40} autres")

    return 0


if __name__ == "__main__":
    sys.exit(main())
