#!/usr/bin/env python3
"""Pose le drapeau du pays deduit de la ville. N'ecrase jamais une icone existante."""
import json, os, random, subprocess, time
from concurrent.futures import ThreadPoolExecutor

ICI = os.path.dirname(os.path.abspath(__file__))
TOK = [l.split("=",1)[1].strip() for l in open(os.path.join(ICI,"..",".env"))
       if l.startswith("NOTION_TOKEN=")][0]
H = {"Authorization": f"Bearer {TOK}", "Notion-Version": "2022-06-28",
     "Content-Type": "application/json"}

# ville ou pays tel qu'il apparait dans Location -> drapeau du pays
PAYS = {
 "Paris":"🇫🇷","Bordeaux":"🇫🇷","France":"🇫🇷","Marseille":"🇫🇷","Lyon":"🇫🇷",
 "Lille":"🇫🇷","Nantes":"🇫🇷","Chambéry":"🇫🇷","Hossegor":"🇫🇷","Bretagne":"🇫🇷",
 "Rochelle":"🇫🇷","Montpellier":"🇫🇷","Nice":"🇫🇷","Toulouse":"🇫🇷",
 "Barcelona":"🇪🇸","Madrid":"🇪🇸","Valencia":"🇪🇸","Sevilla":"🇪🇸","Espagne":"🇪🇸",
 "US":"🇺🇸","SF":"🇺🇸","Los Angeles":"🇺🇸","New York":"🇺🇸","Miami":"🇺🇸","Austin":"🇺🇸",
 "London":"🇬🇧","Ecosse":"🇬🇧","UK":"🇬🇧","Manchester":"🇬🇧",
 "Amsterdam":"🇳🇱","Bruxelles":"🇧🇪","Monaco":"🇲🇨","Munich":"🇩🇪","Berlin":"🇩🇪",
 "Milan":"🇮🇹","Italie":"🇮🇹","Rome":"🇮🇹","Lisbonne":"🇵🇹","Lisbon":"🇵🇹",
 "Argentine":"🇦🇷","Mexique":"🇲🇽","Turquie":"🇹🇷","Inde":"🇮🇳","Chine":"🇨🇳",
 "Bulgarie":"🇧🇬","Liban":"🇱🇧","Maroc":"🇲🇦","Arusha":"🇹🇿","Tanzanie":"🇹🇿",
 "Dubai":"🇦🇪","Canada":"🇨🇦","Montreal":"🇨🇦","Suisse":"🇨🇭","Genève":"🇨🇭",
 "Zurich":"🇨🇭","Dublin":"🇮🇪","Stockholm":"🇸🇪","Copenhague":"🇩🇰","Varsovie":"🇵🇱",
 "Singapour":"🇸🇬","Tokyo":"🇯🇵","Israel":"🇮🇱","Tel Aviv":"🇮🇱","Bresil":"🇧🇷",
 "Sao Paulo":"🇧🇷","Colombie":"🇨🇴","Chili":"🇨🇱","Perou":"🇵🇪","Australie":"🇦🇺",
}

def api(method, path, body=None):
    for essai in range(6):
        cmd = ["curl","-s","--max-time","60","-X",method,
               "https://api.notion.com/v1"+path]
        for k,v in H.items(): cmd += ["-H", f"{k}: {v}"]
        if body is not None: cmd += ["--data-binary","@-"]
        out = subprocess.run(cmd, input=json.dumps(body).encode() if body else None,
                             capture_output=True, timeout=90).stdout
        try: d = json.loads(out.decode())
        except Exception: d = {"object":"error","code":"parse"}
        if d.get("object") != "error": return d
        if d.get("status") == 429 or d.get("code") == "parse":
            time.sleep(1.5*(essai+1) + random.random()); continue
        return d
    return d

rows = json.load(open(os.path.join(ICI,"etat_courant.json")))
cibles = []
for r in rows:
    if r["icon"]: continue
    f = PAYS.get((r["Location"] or "").strip())
    if f: cibles.append((r["id"], r["Nom"], f))

print(f"{len(cibles)} drapeaux a poser")
res = {"ok":0,"ko":0}
def bosse(t):
    pid, nom, f = t
    time.sleep(random.random()*0.5)
    d = api("PATCH", f"/pages/{pid}", {"icon":{"type":"emoji","emoji":f}})
    if d.get("object") == "page": res["ok"] += 1
    else:
        res["ko"] += 1
        print("  KO", nom, json.dumps(d)[:120])

with ThreadPoolExecutor(max_workers=3) as ex:
    list(ex.map(bosse, cibles))
print(res)

manquants = [r["Nom"] for r in rows if not r["icon"] and not PAYS.get((r["Location"] or "").strip())]
if manquants:
    print(f"\nSans ville exploitable ({len(manquants)}) :")
    for n in manquants: print("  -", n)
