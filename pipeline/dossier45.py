#!/usr/bin/env python3
"""Assemble le dossier des scores 4 et 5 a partir des scrapes deja payes."""
import json, os, re, glob
from urllib.parse import unquote

ICI = os.path.dirname(os.path.abspath(__file__))

def cle(u):
    if not u: return ""
    m = re.search(r"linkedin\.com/in/([^/?#]+)", unquote(u).lower())
    return m.group(1).strip("/") if m else ""

# index de tous les profils scrapes
prof = {}
for f in ["profils_all.json","profils2.json","profils10.json","profils5.json","full.json"]:
    p = os.path.join(ICI,f)
    if not os.path.exists(p): continue
    try: d = json.load(open(p))
    except Exception: continue
    if isinstance(d, dict): d = d.get("items", [])
    for it in d:
        if not isinstance(it, dict): continue
        k = it.get("publicIdentifier") or cle(it.get("linkedinUrl") or it.get("url") or "")
        if k: prof.setdefault(k.lower(), it)
print("profils scrapes indexes:", len(prof))

rows = json.load(open(os.path.join(ICI,"etat_courant.json")))
out = []
for r in rows:
    if r["How important they are"] not in ("4","5"): continue
    p = prof.get(cle(r["LKD"]))
    e = []
    if p:
        for x in (p.get("experience") or [])[:6]:
            e.append({
                "poste": x.get("position") or "",
                "boite": x.get("companyName") or "",
                "duree": (x.get("duration") or {}).get("duration") if isinstance(x.get("duration"),dict) else x.get("duration") or "",
                "desc": (x.get("description") or "")[:700],
            })
    out.append({
        "id": r["id"], "nom": r["Nom"], "score": r["How important they are"],
        "coul": r["Couleur"], "pc": r["Point commun humain"][:60],
        "comp": r["Company"], "loc": r["Location"], "exp": r["Expertise"],
        "sec": r["Sector"], "lkd": r["LKD"], "met": r["Met in"],
        "notes": r["Notes on the relationship"][:400],
        "rel": r["Relationship to them"],
        "scrape": None if not p else {
            "headline": p.get("headline") or "",
            "about": (p.get("about") or "")[:2000],
            "loc": (p.get("location") or {}).get("linkedinText") if isinstance(p.get("location"),dict) else "",
            "followers": p.get("followerCount"),
            "exp": e,
            "edu": [f"{(x.get('schoolName') or '')} — {(x.get('degree') or '')} {(x.get('fieldOfStudy') or '')}".strip()
                    for x in (p.get("education") or [])[:4]],
        }
    })

json.dump(out, open(os.path.join(ICI,"dossier45.json"),"w"), ensure_ascii=False, indent=1)
print(f"{len(out)} fiches 4-5")
print("  avec scrape:", sum(1 for o in out if o["scrape"]))
print("  SANS scrape:", sum(1 for o in out if not o["scrape"]))
for o in out:
    if not o["scrape"]: print("    -", o["nom"], "|", o["comp"], "|", o["lkd"][:60])
