# -*- coding: utf-8 -*-
"""Pousse dans le second brain toute personne de Pro Network qui n'y a pas de fiche,
puis construit l'index de routage par domaine.

Ne remplace jamais une fiche existante. Ce que Notion ne dit pas reste vide.
Usage : python3 pipeline/push-brain.py [--go]
"""
import json,os,re,sys,unicodedata,collections
ICI=os.path.dirname(os.path.abspath(__file__)); RACINE=os.path.dirname(ICI)
V=os.path.join(RACINE,"brain/wiki/people")
SYN=os.path.join(RACINE,"brain/wiki/syntheses")

def sansacc(s):
    s=unicodedata.normalize("NFD",s or "")
    return "".join(c for c in s if unicodedata.category(c)!="Mn")
def key(s): return re.sub(r"[^a-z0-9]","",sansacc(s).lower())
def mkslug(s):
    s=re.sub(r"[^a-z0-9]+","-",sansacc(s).lower()).strip("-")
    return re.sub(r"-+","-",s)[:60]
def lslug(u):
    m=re.search(r"linkedin\.com/in/([^/?#]+)",(u or "").lower())
    return m.group(1).rstrip("/") if m else None

base=json.load(open(os.path.join(ICI,"base_full.json")))

# ---------- index du vault existant ----------
vault={}
for f in os.listdir(V):
    if not f.endswith(".md"): continue
    t=open(os.path.join(V,f),encoding="utf-8").read()
    ti=re.search(r"^title:\s*(.+)$",t,re.M); li=re.search(r"^linkedin:\s*(\S+)",t,re.M)
    vault[f[:-3]]={"title":(ti.group(1).strip() if ti else ""),"slug":lslug(li.group(1) if li else "")}
vt={key(v["title"]):k for k,v in vault.items() if v["title"]}
vs={v["slug"]:k for k,v in vault.items() if v["slug"]}

def fiche_de(r):
    """slug de fiche vault correspondant a une ligne Notion, ou None."""
    n=r.get("Nom","").strip()
    if lslug(r.get("LKD")) and lslug(r.get("LKD")) in vs: return vs[lslug(r.get("LKD"))]
    if key(n) in vt: return vt[key(n)]
    return None

# ---------- classement : taxonomie commune ----------
import sys
sys.path.insert(0,ICI)
from domaines import domaine,specialite,ORDRE

# ---------- generation des fiches manquantes ----------
manque=[r for r in base if r.get("Nom","").strip() and not fiche_de(r)]
pris=set(vault.keys()); crees=[]
for r in manque:
    nom=r["Nom"].strip()
    s="person-"+mkslug(nom)
    if not mkslug(nom): continue
    b=s; i=2
    while b in pris: b=f"{s}-{i}"; i+=1
    pris.add(b)
    dom=domaine(r)
    fm=["---","type: person",f"slug: {b}",f"title: {nom}","created: 2026-09-05"]
    if r.get("Company"): fm.append(f'company: {r["Company"]}')
    if r.get("Sector"): fm.append(f'sector: {r["Sector"]}')
    if r.get("Expertise"): fm.append(f'expertise: {r["Expertise"]}')
    if r.get("LKD"): fm.append(f'linkedin: {r["LKD"]}')
    if r.get("Location"): fm.append(f'city: {r["Location"]}')
    if r.get("Met in"): fm.append(f'met-in: {r["Met in"]}')
    if r.get("Couleur"): fm.append(f'seduction-profile: {r["Couleur"]}')
    fm.append(f'domaine: {dom}')
    fm.append(f'network-status: {r.get("Statut") or "Pas commence"}')
    fm += ["mentioned-in:",'  - "[[pro-network]]"','  - "[[synthesis-reseau-par-domaine-2026-09-05]]"',
           "publish: false","---",""]
    body=[]
    if r.get("LKD"): body.append(f'LinkedIn : {r["LKD"]}')
    if r.get("Email"): body.append(f'Email : {r["Email"]}')
    body += ["","---","",f"> 🗂️ **Domaine** : {dom}.",""]
    body += ["## 1. Snapshot",""]
    notes=(r.get("Notes on the relationship") or "").strip()
    if notes: body += [notes,""]
    else:
        ligne=", ".join([x for x in [r.get("Company"),r.get("Expertise"),r.get("Location")] if x])
        body += [(ligne or "⚠️ **Fiche minimale.** Notion ne porte qu'un nom sur cette personne. "
                  "Rien n'a ete recherche, rien n'a ete deduit.")+".",""]
    pc=(r.get("Point commun humain") or "").strip()
    if pc: body += ["## 5. Le cote humain","",pc,""]
    if r.get("Couleur"):
        body += ["## 6. Comment l'aborder","",
                 f'- **🎨 Couleur (DISC)** : **{r["Couleur"]}** [inference].',""]
    body += ["## Sources","",
             f'| Source | URL |',"|---|---|",
             f'| Fiche Notion Pro Network | {r["url"]} |']
    if r.get("LKD"): body.append(f'| LinkedIn | {r["LKD"]} |')
    body += ["","**Confidence level** : "+("moyenne, contenu repris de la fiche Notion." if notes
             else "basse, fiche d'identification sans recherche."),"",
             "## Connexions","","- [[pro-network]] : l'index du reseau.",
             "- [[synthesis-reseau-par-domaine-2026-09-05]] : le routage par domaine.",""]
    crees.append((b,"\n".join(fm+body),nom,dom))

print(f"base {len(base)} | fiches vault {len(vault)} | a creer {len(crees)}")
print("Repartition par domaine des nouvelles fiches :")
for d,n in collections.Counter(x[3] for x in crees).most_common():
    print(f"  {n:>4}  {d}")

if "--go" not in sys.argv:
    print("\nSimulation. Relancer avec --go pour ecrire.")
    raise SystemExit

for b,txt,nom,dom in crees:
    open(os.path.join(V,b+".md"),"w",encoding="utf-8").write(txt)
print(f"{len(crees)} fiches ecrites dans {V}")
