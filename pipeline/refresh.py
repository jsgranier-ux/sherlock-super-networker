#!/usr/bin/env python3
"""Dump complet de Pro Network via l'API REST -> pipeline/etat_courant.json"""
import json, os, subprocess, sys

ICI = os.path.dirname(os.path.abspath(__file__))
DB = TOK = None
for l in open(os.path.join(ICI, "..", ".env")):
    if l.startswith("NOTION_TOKEN="):
        TOK = l.split("=", 1)[1].strip()
    if l.startswith("NOTION_DB_RESEAU="):
        DB = l.split("=", 1)[1].strip()
H = {"Authorization": f"Bearer {TOK}", "Notion-Version": "2022-06-28",
     "Content-Type": "application/json"}

def api(method, path, body=None):
    cmd = ["curl", "-s", "--max-time", "60", "-X", method,
           "https://api.notion.com/v1" + path]
    for k, v in H.items():
        cmd += ["-H", f"{k}: {v}"]
    if body is not None:
        cmd += ["--data-binary", "@-"]
    out = subprocess.run(cmd, input=json.dumps(body).encode() if body else None,
                         capture_output=True, timeout=90).stdout
    return json.loads(out.decode())

def txt(p):
    if not p: return ""
    t = p["type"]
    if t == "title" or t == "rich_text":
        return "".join(x.get("plain_text", "") for x in p[t])
    if t == "select":
        return p[t]["name"] if p[t] else ""
    if t == "url" or t == "email" or t == "phone_number":
        return p[t] or ""
    if t == "date":
        return p[t]["start"] if p[t] else ""
    return ""

CH = ["Nom", "Company", "Location", "Expertise", "Sector", "Couleur", "LKD",
      "How important they are", "Email", "Point commun humain", "Statut",
      "Relationship to them", "Notes on the relationship", "Met in", "Téléphone"]

rows, cur = [], None
while True:
    body = {"page_size": 100}
    if cur: body["start_cursor"] = cur
    d = api("POST", f"/databases/{DB}/query", body)
    if "results" not in d:
        print("ERREUR", json.dumps(d)[:400]); sys.exit(1)
    for r in d["results"]:
        ic = r.get("icon") or {}
        rows.append({
            "id": r["id"].replace("-", ""),
            **{c: txt(r["properties"].get(c)) for c in CH},
            "icon": ic.get("emoji", "") if ic.get("type") == "emoji" else "",
            "has_children": None,
        })
    if not d.get("has_more"): break
    cur = d["next_cursor"]

json.dump(rows, open(os.path.join(ICI, "etat_courant.json"), "w"),
          ensure_ascii=False, indent=1)
print(f"{len(rows)} lignes")
for c in ["Company","Location","Expertise","Sector","Couleur","LKD","Point commun humain","Statut"]:
    print(f"  vide {c}: {sum(1 for r in rows if not r[c])}")
print(f"  vide icon: {sum(1 for r in rows if not r['icon'])}")
