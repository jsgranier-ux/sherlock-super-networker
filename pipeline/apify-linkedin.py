#!/usr/bin/env python3
"""
Cherche l'URL LinkedIn de chaque personne via Apify (harvestapi/linkedin-profile-search-by-name)
et ne retient que les correspondances sures.

Entree  : pipeline/a-chercher.json  -> [{"id","nom","company","location"}, ...]
Sortie  : pipeline/trouves.json     -> [{"id","nom","linkedinUrl","score","raison"}, ...]
          pipeline/incertains.json  -> les cas ou aucun candidat n'est assez sur

Cout observe : 0,004 USD par personne.
"""

import json
import os
import re
import sys
import time
import unicodedata
import subprocess
from concurrent.futures import ThreadPoolExecutor

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.dirname(ICI)
ACTEUR = "harvestapi~linkedin-profile-search-by-name"

# Ville Notion -> fragments attendus dans la localisation LinkedIn
VILLES = {
    "Barcelona": ["barcelona", "barcelone", "catalonia", "cataluna"],
    "Paris": ["paris", "ile-de-france", "île-de-france"],
    "Bordeaux": ["bordeaux", "nouvelle-aquitaine"],
    "Marseille": ["marseille", "provence"],
    "Rochelle": ["rochelle"],
    "France": ["france"],
    "Madrid": ["madrid"],
    "London": ["london", "united kingdom", "england"],
    "US": ["united states", "usa", "new york", "california", "texas", "atlanta"],
    "SF": ["san francisco", "bay area", "california", "palo alto"],
}


def token():
    """Jeton Apify, depuis la variable d'environnement sinon depuis .env."""
    depuis_env = os.environ.get("APIFY_TOKEN")
    if depuis_env:
        return depuis_env.strip()

    chemin = os.path.join(RACINE, ".env")
    if os.path.exists(chemin):
        with open(chemin, encoding="utf-8") as f:
            for l in f:
                if l.startswith("APIFY_TOKEN="):
                    valeur = l.split("=", 1)[1].strip()
                    if valeur:
                        return valeur
    raise SystemExit(
        "APIFY_TOKEN introuvable. Copie .env.example en .env et mets ton jeton "
        "dedans, ou exporte APIFY_TOKEN dans ton shell."
    )


def sansaccent(s):
    s = unicodedata.normalize("NFD", s or "")
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9 ]", " ", s.lower()).strip()


def appel(tok, first, last):
    corps = json.dumps({
        "profileScraperMode": "Short",
        "firstName": first,
        "lastName": last,
        "strictSearch": True,
        "maxPages": 1,
        "maxItems": 6,
    }).encode()
    url = (f"https://api.apify.com/v2/acts/{ACTEUR}/run-sync-get-dataset-items"
           f"?token={tok}&timeout=120")
    out = subprocess.run(
        ["curl", "-s", "--max-time", "180", "-X", "POST", url,
         "-H", "Content-Type: application/json", "--data-binary", "@-"],
        input=corps, capture_output=True, check=True).stdout
    return json.loads(out.decode())


def noter(cand, personne):
    """Score de confiance. Le nom doit correspondre, le reste confirme."""
    nom_cand = sansaccent(cand.get("name"))
    nom_att = sansaccent(personne["nom"])
    mots_att = [m for m in nom_att.split() if len(m) > 2]
    if not mots_att or not all(m in nom_cand for m in mots_att):
        return 0, "nom ne correspond pas"

    score, raisons = 1, ["nom ok"]

    loc = cand.get("location") or {}
    loc_txt = sansaccent(loc.get("linkedinText") if isinstance(loc, dict) else loc)
    attendus = VILLES.get(personne.get("location") or "", [])
    if attendus:
        if any(f in loc_txt for f in attendus):
            score += 2
            raisons.append("ville ok")
        else:
            score -= 1
            raisons.append("ville differente")

    boite = sansaccent(personne.get("company") or "")
    if boite and len(boite) > 2:
        blob = sansaccent(json.dumps(cand, ensure_ascii=False))
        if boite.split()[0] in blob:
            score += 3
            raisons.append("boite ok")

    return score, ", ".join(raisons)


def main():
    tok = token()
    with open(os.path.join(ICI, "a-chercher.json"), encoding="utf-8") as f:
        gens = json.load(f)

    trouves, incertains = [], []
    cout = 0.0

    def bosse(p):
        bouts = (p["nom"] or "").split()
        if len(bouts) < 2:
            return ("inc", {**p, "raison": "un seul mot dans le nom"})
        first, last = bouts[0], " ".join(bouts[1:])

        try:
            res = appel(tok, first, last)
        except Exception as e:
            return ("inc", {**p, "raison": f"erreur Apify : {e}"})

        notes = sorted(((noter(c, p), c) for c in res),
                       key=lambda x: -x[0][0])

        if notes and notes[0][0][0] >= 3:
            (sc, raison), c = notes[0]
            second = notes[1][0][0] if len(notes) > 1 else 0
            if sc > second:
                print(f"OK   {p['nom']:<34} -> {c.get('linkedinUrl')}", flush=True)
                return ("ok", {"id": p["id"], "nom": p["nom"],
                               "linkedinUrl": c.get("linkedinUrl"),
                               "nomLinkedIn": c.get("name"),
                               "score": sc, "raison": raison})

        print(f"--   {p['nom']:<34} incertain", flush=True)
        return ("inc", {**p, "raison": "aucun candidat assez sur",
                        "candidats": [{"name": c.get("name"),
                                       "url": c.get("linkedinUrl"),
                                       "loc": (c.get("location") or {}).get("linkedinText")
                                       if isinstance(c.get("location"), dict) else None}
                                      for _, c in notes[:3]]})

    with ThreadPoolExecutor(max_workers=8) as ex:
        for kind, data in ex.map(bosse, gens):
            (trouves if kind == "ok" else incertains).append(data)
            cout += 0.004

    for nom, data in (("trouves.json", trouves), ("incertains.json", incertains)):
        with open(os.path.join(ICI, nom), "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    print(f"\n{len(trouves)} trouves, {len(incertains)} incertains, "
          f"cout estime {cout:.3f} USD")


if __name__ == "__main__":
    sys.exit(main())
