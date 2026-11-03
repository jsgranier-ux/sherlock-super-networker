# -*- coding: utf-8 -*-
"""Importe l'export LinkedIn des contacts ESCP dans Pro Network.
Fiches d'identification (score 2) : colonnes factuelles + une note sourcee.
Aucune recherche web, aucune inference. Ce que le CSV ne dit pas reste vide.
Usage : python3 pipeline/import-escp.py <export LinkedIn .csv> [--go]
"""
import csv,json,re,sys,time,subprocess,unicodedata,os
ICI=os.path.dirname(os.path.abspath(__file__)); RACINE=os.path.dirname(ICI)
ARGS=[a for a in sys.argv[1:] if not a.startswith("--")]
if not ARGS: sys.exit("usage : python3 pipeline/import-escp.py <export LinkedIn .csv> [--go]")
CSV=ARGS[0]
DB=[l.split('=',1)[1].strip() for l in open(os.path.join(RACINE,'.env')) if l.startswith('NOTION_DB_RESEAU=')][0]
TOK=[l.split('=',1)[1].strip() for l in open(os.path.join(RACINE,'.env')) if l.startswith('NOTION_TOKEN=')][0]
H={'Authorization':f'Bearer {TOK}','Notion-Version':'2022-06-28','Content-Type':'application/json'}

def api(m,p,b=None):
    cmd=["curl","-s","--max-time","60","-X",m,"https://api.notion.com/v1"+p]
    for k,v in H.items(): cmd+=["-H",f"{k}: {v}"]
    if b: cmd+=["--data-binary","@-"]
    for _ in range(5):
        out=subprocess.run(cmd,input=json.dumps(b).encode() if b else None,capture_output=True,timeout=90).stdout
        r=json.loads(out.decode())
        if r.get('status')==429: time.sleep(2); continue
        return r
    return {}

def sa(s):
    s=unicodedata.normalize("NFD",s or "")
    s="".join(c for c in s if unicodedata.category(c)!="Mn")
    return re.sub(r"[^a-z0-9]","",s.lower())
def slug(u):
    m=re.search(r"linkedin\.com/in/([^/?#]+)",(u or "").lower())
    return m.group(1).rstrip("/") if m else None

VILLES={"paris":"Paris","madrid":"Madrid","londres":"London","francia":"France",
 "barcelona":"Barcelona","milan":"Italie","turin":"Italie","italia":"Italie",
 "dubai":"Dubai","estadosunidos":"US","amsterdam":"Amsterdam","lyon":"Lyon",
 "marsella":"Marseille","bruselas":"Bruxelles","munich":"Munich","nantes":"Nantes",
 "montpellier":"Montpellier","monaco":"Monaco","losangeles":"Los Angeles","canada":"Canada",
 "burdeos":"Bordeaux","lille":"France","toulouse":"France","niza":"France"}
def ville(v):
    tete=sa(v.split(",")[0].replace(" y alrededores","").replace("Área metropolitana de ",""))
    return VILLES.get(tete,"")

# Expertise : uniquement les correspondances sans ambiguite
EXP=[("chief of staff","Chief of Staff"),("co-founder","Founder"),("cofounder","Founder"),
 ("founder","Founder"),("ceo","CEO"),("cto","CTO"),("cfo","CFO"),("coo","COO"),("cmo","CMO"),
 ("private equity","Finance"),("investment banking","Finance"),("m&a","Finance"),
 ("private banker","Finance"),("audit","Finance"),("accounting","Finance"),
 ("equity research","Finance"),("asset management","Finance"),("fixed income","Finance"),
 ("financial","Finance"),("finance","Finance"),("banking","Finance"),
 ("venture capital","Investor"),("investor","Investor"),
 ("data scientist","Data"),("data analyst","Data"),("data engineer","Data"),
 ("software engineer","Dev"),("developer","Dev"),("developpeur","Dev"),
 ("product manager","Product"),("product owner","Product"),
 ("recruit","Recruteur"),("talent acquisition","Recruteur"),
 ("legal","Legal"),("lawyer","Legal"),("juriste","Legal"),
 ("partnership","Partnerships"),("business development","Sales"),
 ("account executive","Sales"),("sales","Sales"),
 ("growth","Growth"),("brand","Branding"),("design","Design"),
 ("project manager","Project manager"),("pmo","Project manager"),
 ("supply chain","Project manager"),("procurement","Project manager")]
def expertise(t):
    b=(t or "").lower()
    for k,v in EXP:
        if k in b: return v
    return ""

SEC=[("private equity","Finance"),("investment banking","Finance"),("m&a","Finance"),
 ("private banking","Finance"),("banking","Finance"),("finance","Finance"),
 ("financial","Finance"),("accounting","Finance"),("fixed income","Finance"),
 ("payments","Finance"),("audit","Finance"),("venture","VC"),
 ("luxury","Retail"),("fashion","Retail"),("retail","Retail"),
 ("tech","Tech"),("software","Software"),("data","Data")]
def secteur(s):
    b=(s or "").lower()
    for k,v in SEC:
        if k in b: return v
    return ""

def sel(v): return {"select":{"name":v}} if v else {"select":None}
def rt(v): return {"rich_text":[{"text":{"content":v[:1900]}}]} if v else {"rich_text":[]}

base=json.load(open(os.path.join(ICI,"base_full.json")))
bslug={slug(x.get("LKD")) for x in base if slug(x.get("LKD"))}
bnom={sa(x.get("Nom")) for x in base if x.get("Nom")}

rows=list(csv.DictReader(open(CSV,encoding="utf-8-sig")))
new=[r for r in rows if not((slug(r["url"]) and slug(r["url"]) in bslug) or sa(r["prenom"]+r["nom"]) in bnom)]

pages=[]
for r in new:
    nom=f'{r["prenom"].strip()} {r["nom"].strip()}'
    prev=[x for x in (r["company_prev1"],r["company_prev2"]) if x.strip()]
    note=f'{r["jobtitle"].strip()} chez {r["company_actuelle"].strip()}.' if r["company_actuelle"].strip() else f'{r["jobtitle"].strip()}.'
    if prev: note+=" Avant : "+", ".join(prev)+"."
    if r["ville"].strip(): note+=f' Basé à {r["ville"].strip()}.'
    if r["secteur"].strip(): note+=f' Secteur déclaré : {r["secteur"].strip()}.'
    note+=" Source : export LinkedIn des contacts ESCP, importé le 2026-09-05. Fiche d'identification, non enrichie."
    props={"Nom":{"title":[{"text":{"content":nom}}]},
      "Company":rt(r["company_actuelle"].strip()),
      "LKD":{"url":r["url"].strip() or None},
      "Met in":sel("ESCP"),
      "How important they are":sel("2"),
      "Location":sel(ville(r["ville"])),
      "Expertise":sel(expertise(r["jobtitle"])),
      "Sector":sel(secteur(r["secteur"])),
      "Notes on the relationship":rt(note)}
    pages.append((nom,props))

print(f"{len(rows)} lignes CSV, {len(rows)-len(new)} deja en base, {len(pages)} a creer")
print("Location remplie :",sum(1 for _,p in pages if p["Location"]["select"]))
print("Expertise remplie:",sum(1 for _,p in pages if p["Expertise"]["select"]))
print("Sector rempli    :",sum(1 for _,p in pages if p["Sector"]["select"]))
for n,p in pages[:3]:
    print("---",n,"|",p["Location"]["select"],"|",p["Expertise"]["select"],"|",p["Sector"]["select"])
    print("   ",p["Notes on the relationship"]["rich_text"][0]["text"]["content"][:160])

if "--go" not in sys.argv:
    print("\nSimulation. Relancer avec --go pour ecrire.")
    raise SystemExit

ok=err=0
for i,(nom,props) in enumerate(pages,1):
    r=api("POST","/pages",{"parent":{"database_id":DB},"properties":props})
    if r.get("object")=="page": ok+=1
    else:
        err+=1; print("ECHEC",nom,str(r)[:180])
    if i%25==0: print(f"  {i}/{len(pages)}",flush=True)
    time.sleep(0.34)
print(f"cree {ok}, echecs {err}")
