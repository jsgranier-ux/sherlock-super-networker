#!/usr/bin/env python3
"""Mode Full : remonte poste et boite pour trancher les homonymes."""
import json, os, re, subprocess, unicodedata
from concurrent.futures import ThreadPoolExecutor

ICI=os.path.dirname(os.path.abspath(__file__)); RACINE=os.path.dirname(ICI)
ACTEUR="harvestapi~linkedin-profile-search-by-name"
TOK=[l.split("=",1)[1].strip() for l in open(os.path.join(RACINE,".env")) if l.startswith("APIFY_TOKEN=")][0]

def sa(s):
    s=unicodedata.normalize("NFD",s or ""); s="".join(c for c in s if unicodedata.category(c)!="Mn")
    return re.sub(r"[^a-z0-9 ]"," ",s.lower()).strip()

def appel(f,l):
    body=json.dumps({"profileScraperMode":"Full","firstName":f,"lastName":l,
                     "strictSearch":True,"maxPages":1,"maxItems":6}).encode()
    url=f"https://api.apify.com/v2/acts/{ACTEUR}/run-sync-get-dataset-items?token={TOK}&timeout=180"
    out=subprocess.run(["curl","-s","--max-time","240","-X","POST",url,
                        "-H","Content-Type: application/json","--data-binary","@-"],
                       input=body,capture_output=True).stdout
    return json.loads(out.decode())

def champs(c):
    pos=c.get("headline") or ""
    exp=(c.get("experience") or c.get("positions") or [])
    boite=""
    if exp and isinstance(exp,list):
        e=exp[0]
        boite=(e.get("companyName") or e.get("company") or "") if isinstance(e,dict) else ""
        if not pos and isinstance(e,dict): pos=e.get("position") or e.get("title") or ""
    loc=c.get("location") or {}
    return pos,(boite or c.get("currentCompanyName") or ""),(loc.get("linkedinText") if isinstance(loc,dict) else loc)

def bosse(p):
    b=(p["nom"] or "").split()
    if len(b)<2: return None
    try: res=appel(b[0]," ".join(b[1:]))
    except Exception: return None
    cands=[]
    for c in res:
        if not all(m in sa(c.get("name")) for m in [m for m in sa(p["nom"]).split() if len(m)>2]): continue
        pos,boite,loc=champs(c)
        cands.append({"url":c.get("linkedinUrl"),"nom":c.get("name"),
                      "poste":pos[:90],"boite":boite[:50],"loc":loc})
    print(f"{p['nom']:<32} {len(cands)} candidats",flush=True)
    return {"id":p["id"],"nom":p["nom"],"companyNotion":p.get("company"),
            "locNotion":p.get("location"),"candidats":cands[:4]}

gens=[x for x in json.load(open(os.path.join(ICI,"incertains.json")))
      if len((x.get("nom") or "").split())>=2]
with ThreadPoolExecutor(max_workers=8) as ex:
    r=[x for x in ex.map(bosse,gens) if x]
json.dump(r,open(os.path.join(ICI,"full.json"),"w"),ensure_ascii=False,indent=1)
print(f"\n{len(r)} traites, cout ~{len(r)*0.006:.2f} USD")
