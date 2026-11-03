# -*- coding: utf-8 -*-
"""Construit l'index de routage du reseau, par domaine puis par specialite.
C'est la page que Sherlock lit quand Jules demande "qui je connais qui fait X".
Usage : python3 pipeline/index-domaines.py
"""
import json,os,re,unicodedata,collections
ICI=os.path.dirname(os.path.abspath(__file__)); RACINE=os.path.dirname(ICI)
V=os.path.join(RACINE,"brain/wiki/people"); SYN=os.path.join(RACINE,"brain/wiki/syntheses")
def sansacc(s):
    s=unicodedata.normalize("NFD",s or "")
    return "".join(c for c in s if unicodedata.category(c)!="Mn")
def key(s): return re.sub(r"[^a-z0-9]","",sansacc(s).lower())
def lslug(u):
    m=re.search(r"linkedin\.com/in/([^/?#]+)",(u or "").lower())
    return m.group(1).rstrip("/") if m else None

base=json.load(open(os.path.join(ICI,"base_full.json")))
vault={}
for f in os.listdir(V):
    if not f.endswith(".md"): continue
    t=open(os.path.join(V,f),encoding="utf-8").read()
    ti=re.search(r"^title:\s*(.+)$",t,re.M); li=re.search(r"^linkedin:\s*(\S+)",t,re.M)
    dm=re.search(r"^domaine:\s*(.+)$",t,re.M)
    vault[f[:-3]]={"title":(ti.group(1).strip() if ti else ""),"slug":lslug(li.group(1) if li else ""),
                   "dom":(dm.group(1).strip() if dm else "")}
vt={key(v["title"]):k for k,v in vault.items() if v["title"]}
vs={v["slug"]:k for k,v in vault.items() if v["slug"]}

# ---------- classement : taxonomie commune ----------
import sys
sys.path.insert(0,ICI)
from domaines import domaine,specialite,ORDRE

def fiche(r):
    if lslug(r.get("LKD")) and lslug(r.get("LKD")) in vs: return vs[lslug(r.get("LKD"))]
    return vt.get(key(r.get("Nom","")))

def ligne(r):
    f=fiche(r); nom=r.get("Nom","").strip()
    lien=f"[[{f}|{nom}]]" if f else f"**{nom}** (pas de fiche)"
    bouts=[x for x in (r.get("Company"),r.get("Expertise"),r.get("Location")) if x]
    q=" - ".join(bouts)
    sc=r.get("How important they are",""); st=r.get("Statut","")
    tail=r.get("Met in","") or "chemin inconnu"
    if st: tail+=f", {st}"
    if sc: tail+=f", importance {sc}"
    return f"- {lien}" + (f" - {q}" if q else "") + f" - *{tail}*"

groupes=collections.defaultdict(lambda: collections.defaultdict(list))
for r in base:
    if not r.get("Nom","").strip(): continue
    d=domaine(r); groupes[d][specialite(d,r)].append(r)

ordre=ORDRE
# relation inverse : cette page reference toutes les fiches qu'elle range
refs=sorted({fiche(r) for r in base if r.get("Nom","").strip() and fiche(r)})
bloc_refs="\n".join(f'  - "[[{s}]]"' for s in refs)

out=[]
out.append("""---
type: synthesis
slug: synthesis-reseau-par-domaine-2026-09-05
title: "Reseau pro range par domaine et par specialite"
created: 2026-09-05
reads-from:
  - "[[pro-network]]"
mentioned-in:
  - "[[pro-network]]"
references:
""" + bloc_refs + """
publish: false
---

> 🗂️ **L'index de routage du reseau complet.** Genere depuis la base Notion Pro Network le 2026-09-05, %d personnes. C'est la page a ouvrir quand Jules demande *"qui je connais qui fait X"*, avant [[pro-network]] qui porte le commentaire editorial.

## Comment s'en servir

1. **Trouver le domaine**, puis la **specialite**. Les deux titres sont faits pour etre grepes.
2. Chaque ligne donne, dans l'ordre : la fiche, la boite, l'expertise, la ville, puis en italique **le chemin d'intro**, le statut et l'importance.
3. **Le chemin est la seule information qui compte apres le nom.** `ESCP`, `Kalent`, `Mate`, `Family`, `Hossegor` sont des liens directs. `Intro X` passe par X. `LinkedIn` est froid. `chemin inconnu` veut dire que la colonne `Met in` est vide, pas que le contact est froid.
4. **Sortir 1 a 3 profils maximum**, jamais la liste entiere. C'est la regle de `brain/_system/domains.md`.

## Ce que cet index ne dit pas

Le classement vient des colonnes `Sector`, `Expertise` et du texte des notes de Notion. Une personne dont ces champs sont vides tombe dans **Autres et a qualifier**, meme si elle est la meilleure du reseau sur un sujet. Ce n'est pas un jugement, c'est un trou de donnee.

Les fiches marquees *importance 2* et venues de l'export ESCP sont des **fiches d'identification** : poste, boite, ville, rien de plus. Aucune recherche n'a ete faite dessus. Le dire avant de les proposer.
""" % len([r for r in base if r.get("Nom","").strip()]))

for d in ordre:
    if d not in groupes: continue
    tot=sum(len(v) for v in groupes[d].values())
    out.append(f"\n---\n\n## {d}\n\n*{tot} personnes.*\n")
    spes=sorted(groupes[d].items(),key=lambda kv:(kv[0]=="Autres du domaine",-len(kv[1])))
    for spe,gens in spes:
        if spe and len(groupes[d])>1: out.append(f"\n### {spe}\n")
        gens.sort(key=lambda r:(-(int(r["How important they are"]) if r.get("How important they are","").isdigit() else 0), r.get("Nom","")))
        out += [ligne(r) for r in gens]
        out.append("")

out.append("\n---\n\n## Connexions\n\n- [[pro-network]] : l'index annote, avec le commentaire editorial.\n- [[project-kalent-us]], [[project-sf-sprint-2026]] : les missions contre lesquelles un contact se juge.\n")
p=os.path.join(SYN,"synthesis-reseau-par-domaine-2026-09-05.md")
open(p,"w",encoding="utf-8").write("\n".join(out))
print("ecrit:",p)
print("lignes:",len(out))
for d in ordre:
    if d in groupes:
        print(f"  {sum(len(v) for v in groupes[d].values()):>4}  {d}  ({len(groupes[d])} specialites)")
sans=sum(1 for r in base if r.get("Nom","").strip() and not fiche(r))
print("personnes sans fiche vault:",sans)
