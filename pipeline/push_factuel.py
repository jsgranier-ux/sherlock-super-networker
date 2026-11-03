#!/usr/bin/env python3
"""Comble les colonnes factuelles vides de Pro Network depuis les profils Apify.

Ne remplit QUE ce qui est vide. N'ecrase jamais rien, ni une colonne du proprietaire.
Company vient de l'experience la plus recente, Location de la localisation LinkedIn
mappee sur une option existante de la base.

Usage : python3 pipeline/push_factuel.py [--dry]
"""
import json, subprocess, sys, time, random
from collections import Counter
from concurrent.futures import ThreadPoolExecutor

TOK = [l.split('=', 1)[1].strip() for l in open('.env') if l.startswith('NOTION_TOKEN=')][0]
H = {'Authorization': f'Bearer {TOK}', 'Notion-Version': '2022-06-28', 'Content-Type': 'application/json'}
DRY = '--dry' in sys.argv

# option Location de la base -> fragments attendus dans la localisation LinkedIn
VILLES = {
    'SF': ['san francisco', 'bay area', 'palo alto', 'menlo park', 'mountain view', 'berkeley'],
    'Barcelona': ['barcelona', 'barcelone', 'catalonia', 'cataluna', 'catalunya'],
    'Paris': ['paris', 'ile-de-france', 'île-de-france'],
    'Madrid': ['madrid'],
    'London': ['london', 'england', 'united kingdom'],
    'Bordeaux': ['bordeaux', 'nouvelle-aquitaine'],
    'Marseille': ['marseille', 'provence'],
    'Rochelle': ['rochelle'],
    'Amsterdam': ['amsterdam', 'netherlands'],
    'Bruxelles': ['brussels', 'bruxelles', 'belgium', 'belgique'],
    'France': ['france'],
    'US': ['united states', 'new york', 'california', 'texas', 'boston', 'chicago',
           'los angeles', 'seattle', 'miami', 'austin'],
}
ORDRE = ['SF', 'Barcelona', 'Paris', 'Madrid', 'London', 'Bordeaux', 'Marseille',
         'Rochelle', 'Amsterdam', 'Bruxelles', 'US', 'France']  # du plus precis au plus large


def ville(txt):
    t = (txt or '').lower()
    for v in ORDRE:
        if any(f in t for f in VILLES[v]):
            return v
    return None


def api(method, path, body=None):
    cmd = ["curl", "-s", "--max-time", "60", "-X", method, "https://api.notion.com/v1" + path]
    for k, v in H.items():
        cmd += ["-H", f"{k}: {v}"]
    if body:
        cmd += ["--data-binary", "@-"]
    for a in range(6):
        out = subprocess.run(cmd, input=json.dumps(body).encode() if body else None,
                             capture_output=True, timeout=90).stdout
        try:
            r = json.loads(out.decode())
        except Exception:
            time.sleep(1 + a); continue
        if r.get('status') == 429:
            time.sleep(1.5 * (a + 1) + random.random()); continue
        return r
    return {}


gens = {g['id']: g for g in json.load(open('pipeline/statut.json'))}
profils = [p for p in json.load(open('pipeline/profils_riches.json')) if p.get('id')]


def bosse(p):
    g = gens.get(p['id'])
    if not g:
        return 'inconnu'
    upd = {}
    if not g['company'].strip() and p['experience']:
        b = p['experience'][0]['boite']
        if b:
            upd['Company'] = {'rich_text': [{'type': 'text', 'text': {'content': b[:100]}}]}
    if not g['location'].strip():
        v = ville(p['location'])
        if v:
            upd['Location'] = {'select': {'name': v}}
    if not upd:
        return 'rien'
    if DRY:
        print('DRY', g['nom'], '->', {k: str(v)[:60] for k, v in upd.items()}, flush=True)
        return 'dry'
    r = api('PATCH', f"/pages/{p['id']}", {'properties': upd})
    if r.get('object') != 'page':
        print('KO', g['nom'], str(r)[:150], flush=True)
        return 'ko'
    print('OK', g['nom'], '|', ' + '.join(upd), flush=True)
    return 'ok'


with ThreadPoolExecutor(max_workers=4) as ex:
    res = list(ex.map(bosse, profils))
print('\n', dict(Counter(res)))
