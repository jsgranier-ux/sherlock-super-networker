#!/usr/bin/env python3
"""Pousse Couleur + Point commun humain, et ajoute le bloc DISC/seduction dans le corps."""
import glob, json, os, random, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor

ICI = os.path.dirname(os.path.abspath(__file__))
TOK = [l.split("=",1)[1].strip() for l in open(os.path.join(ICI,"..",".env"))
       if l.startswith("NOTION_TOKEN=")][0]
H = {"Authorization": f"Bearer {TOK}", "Notion-Version": "2022-06-28",
     "Content-Type": "application/json"}
EMO = {"rouge":"🔴","jaune":"🟡","vert":"🟢","bleu":"🔵"}

def api(method, path, body=None):
    for essai in range(6):
        cmd = ["curl","-s","--max-time","60","-X",method,"https://api.notion.com/v1"+path]
        for k,v in H.items(): cmd += ["-H", f"{k}: {v}"]
        if body is not None: cmd += ["--data-binary","@-"]
        out = subprocess.run(cmd, input=json.dumps(body).encode() if body else None,
                             capture_output=True, timeout=90).stdout
        try: d = json.loads(out.decode())
        except Exception: d = {"object":"error","code":"parse"}
        if d.get("object") != "error": return d
        if d.get("status") == 429 or d.get("code") == "parse":
            time.sleep(1.5*(essai+1)+random.random()); continue
        return d
    return d

rows = {r["Nom"].strip(): r for r in json.load(open(os.path.join(ICI,"etat_courant.json")))}
items = []
for f in sorted(glob.glob(os.path.join(ICI,"assign","lot*.json"))):
    items += json.load(open(f))
print(f"{len(items)} assignations chargees")

for i in items: i["nom"] = i["nom"].strip()
manquants = [i["nom"] for i in items if i["nom"] not in rows]
if manquants:
    print("NOMS INTROUVABLES :", manquants); sys.exit(1)

res = {"ok":0,"ko":0,"corps":0}
def bosse(it):
    r = rows[it["nom"]]
    time.sleep(random.random()*0.6)
    props = {"Couleur":{"select":{"name":it["coul"]}},
             "Point commun humain":{"rich_text":[{"text":{"content":it["pc"][:1900]}}]}}
    d = api("PATCH", f"/pages/{r['id']}", {"properties":props})
    if d.get("object") != "page":
        res["ko"] += 1; print("  KO", it["nom"], json.dumps(d)[:140]); return
    res["ok"] += 1
    # bloc de lecture dans le corps, ajoute une seule fois
    ex = api("GET", f"/blocks/{r['id']}/children?page_size=100")
    deja = any("Lecture DISC" in "".join(
                 x.get("plain_text","") for x in (b.get(b["type"],{}).get("rich_text") or []))
               for b in ex.get("results",[]))
    if deja: return
    blocs = [
      {"object":"block","type":"heading_3","heading_3":{"rich_text":[
         {"text":{"content":"Lecture DISC & séduction"}}]}},
      {"object":"block","type":"callout","callout":{
         "icon":{"type":"emoji","emoji":EMO[it["coul"]]},
         "rich_text":[{"text":{"content":f"Couleur : {it['coul']} · Archétype : {it['arch']}"}}]}},
      {"object":"block","type":"paragraph","paragraph":{"rich_text":[
         {"text":{"content":"Levier — "}, "annotations":{"bold":True}},
         {"text":{"content":it["lev"]}}]}},
      {"object":"block","type":"paragraph","paragraph":{"rich_text":[
         {"text":{"content":"Point commun — "}, "annotations":{"bold":True}},
         {"text":{"content":it["pc"]}}]}},
      {"object":"block","type":"paragraph","paragraph":{"rich_text":[
         {"text":{"content":"Couleur et archétype sont des inférences, lues sur le profil public et les notes. À corriger après le premier vrai échange.",
                  },"annotations":{"italic":True,"color":"gray"}}]}},
    ]
    b = api("PATCH", f"/blocks/{r['id']}/children", {"children":blocs})
    if b.get("object") == "list": res["corps"] += 1

with ThreadPoolExecutor(max_workers=3) as ex:
    list(ex.map(bosse, items))
print(res)
