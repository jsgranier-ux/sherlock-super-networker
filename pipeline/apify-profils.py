#!/usr/bin/env python3
"""Scrape en masse les profils LinkedIn deja connus, pour nourrir la redaction des fiches.

Entree  : pipeline/statut.json (produit par fetch_statut.py)
Sortie  : pipeline/profils_riches.json

Usage :
  python3 pipeline/apify-profils.py --test          # 3 profils, pour valider l'acteur
  python3 pipeline/apify-profils.py --statut Met    # tout un statut
  python3 pipeline/apify-profils.py                 # tous ceux qui ont un Statut non vide
"""
import json, os, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.dirname(ICI)
ACTEUR = "harvestapi~linkedin-profile-scraper"
TOK = [l.split("=", 1)[1].strip() for l in open(os.path.join(RACINE, ".env"))
       if l.startswith("APIFY_TOKEN=")][0]

LOT = 25          # profils par run Apify
PARALLELE = 4     # runs simultanes


def run_apify(urls):
    body = json.dumps({"profileScraperMode": "Profile details no email ($4 per 1k)", "queries": urls,
                       "maxItems": len(urls)}).encode()
    url = (f"https://api.apify.com/v2/acts/{ACTEUR}/run-sync-get-dataset-items"
           f"?token={TOK}&timeout=600")
    out = subprocess.run(["curl", "-s", "--max-time", "660", "-X", "POST", url,
                          "-H", "Content-Type: application/json", "--data-binary", "@-"],
                         input=body, capture_output=True).stdout
    try:
        return json.loads(out.decode())
    except Exception:
        return [{"_erreur": out.decode()[:400]}]


def compact(c):
    """Ne garde que ce qui sert a rediger une fiche."""
    exp = []
    for e in (c.get("experience") or [])[:6]:
        if not isinstance(e, dict):
            continue
        exp.append({
            "poste": e.get("position") or e.get("title") or "",
            "boite": e.get("companyName") or e.get("company") or "",
            "duree": (e.get("duration") or e.get("dateRange") or ""),
            "desc": (e.get("description") or "")[:400],
        })
    edu = []
    for e in (c.get("education") or [])[:4]:
        if isinstance(e, dict):
            edu.append({"ecole": e.get("schoolName") or e.get("title") or "",
                        "diplome": e.get("degree") or e.get("subtitle") or ""})
    loc = c.get("location")
    if isinstance(loc, dict):
        loc = loc.get("linkedinText") or loc.get("parsed") or ""
    return {
        "url": c.get("linkedinUrl") or c.get("publicIdentifier") or "",
        "nom": c.get("name") or ((c.get("firstName") or "") + " " + (c.get("lastName") or "")).strip(),
        "headline": c.get("headline") or "",
        "about": (c.get("about") or c.get("summary") or "")[:1200],
        "location": loc or "",
        "followers": c.get("followersCount") or c.get("followers") or None,
        "experience": exp,
        "education": edu,
        "langues": [l.get("language") if isinstance(l, dict) else l
                    for l in (c.get("languages") or [])][:6],
    }


def main():
    d = json.load(open(os.path.join(ICI, "statut.json")))
    args = sys.argv[1:]
    if "--test" in args:
        cible = [x for x in d if x["lkd"].startswith("http") and "linkedin.com" in x["lkd"]][:3]
    elif "--statut" in args:
        s = args[args.index("--statut") + 1]
        cible = [x for x in d if x["statut"] == s and "linkedin.com" in x["lkd"]]
    elif "--tous" in args:
        import os as _os
        vus = set()
        f = _os.path.join(ICI, "profils_riches.json")
        if _os.path.exists(f):
            vus = {p["id"] for p in json.load(open(f)) if p.get("id")}
        cible = [x for x in d if "linkedin.com" in x["lkd"] and x["id"] not in vus]
    elif "--neufs" in args:
        import os as _os
        vus = set()
        f = _os.path.join(ICI, "profils_riches.json")
        if _os.path.exists(f):
            vus = {p["id"] for p in json.load(open(f)) if p.get("id")}
        cible = [x for x in d if x["statut"] and "linkedin.com" in x["lkd"] and x["id"] not in vus]
    else:
        cible = [x for x in d if x["statut"] and "linkedin.com" in x["lkd"]]

    urls = [x["lkd"].split("?")[0] for x in cible]
    par_url = {u: x for u, x in zip(urls, cible)}
    print(f"{len(urls)} profils a scraper, cout estime ~{len(urls)*0.004:.2f} USD", flush=True)

    lots = [urls[i:i + LOT] for i in range(0, len(urls), LOT)]
    res = []
    with ThreadPoolExecutor(max_workers=PARALLELE) as ex:
        for i, out in enumerate(ex.map(run_apify, lots)):
            if isinstance(out, dict) or (out and isinstance(out[0], dict) and out[0].get("_erreur")):
                print("ERREUR lot", i, str(out)[:300], flush=True)
                continue
            res += out
            print(f"lot {i+1}/{len(lots)} : {len(out)} profils", flush=True)

    sortie = []
    for c in res:
        p = compact(c)
        src = par_url.get(p["url"]) or par_url.get(p["url"] + "/")
        if src:
            p["id"] = src["id"]
            p["nomNotion"] = src["nom"]
            p["statut"] = src["statut"]
            p["score"] = src["score"]
        sortie.append(p)

    chemin = os.path.join(ICI, "profils_riches.json")
    if ("--neufs" in args or "--tous" in args) and os.path.exists(chemin):
        anciens = json.load(open(chemin))
        vus = {p.get("id") for p in sortie if p.get("id")}
        sortie = [p for p in anciens if p.get("id") not in vus] + sortie
    json.dump(sortie, open(chemin, "w"), ensure_ascii=False, indent=1)
    print(f"\n{len(sortie)} profils ecrits dans {chemin}")
    print(f"apparies a une ligne Notion : {sum(1 for p in sortie if p.get('id'))}")


if __name__ == "__main__":
    main()
