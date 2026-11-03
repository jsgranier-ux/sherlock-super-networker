#!/usr/bin/env python3
"""Sort toutes les lignes de Pro Network qui portent un Statut, dans un JSON de travail."""
import json, subprocess, sys, time

DB = [l.split('=', 1)[1].strip() for l in open('.env') if l.startswith('NOTION_DB_RESEAU=')][0]
TOK = [l.split('=', 1)[1].strip() for l in open('.env') if l.startswith('NOTION_TOKEN=')][0]
H = {'Authorization': f'Bearer {TOK}', 'Notion-Version': '2022-06-28', 'Content-Type': 'application/json'}


def api(method, path, body=None):
    cmd = ["curl", "-s", "--max-time", "60", "-X", method, "https://api.notion.com/v1" + path]
    for k, v in H.items():
        cmd += ["-H", f"{k}: {v}"]
    if body:
        cmd += ["--data-binary", "@-"]
    for attempt in range(6):
        out = subprocess.run(cmd, input=json.dumps(body).encode() if body else None,
                             capture_output=True, timeout=90).stdout
        try:
            r = json.loads(out.decode())
        except Exception:
            time.sleep(1.0 * (attempt + 1)); continue
        if r.get('status') == 429 or r.get('code') == 'rate_limited':
            time.sleep(1.5 * (attempt + 1)); continue
        return r
    return {'error': 'rate limit persistant'}


def plain(prop):
    if prop is None:
        return ''
    t = prop.get('type')
    if t in ('rich_text', 'title'):
        return ''.join(x.get('plain_text', '') for x in prop[t])
    if t == 'select':
        return (prop[t] or {}).get('name', '') if prop[t] else ''
    if t == 'url':
        return prop[t] or ''
    if t == 'email':
        return prop[t] or ''
    return ''


rows, cursor = [], None
while True:
    body = {'page_size': 100}
    if cursor:
        body['start_cursor'] = cursor
    r = api('POST', f'/databases/{DB}/query', body)
    if 'results' not in r:
        print('ERREUR', json.dumps(r)[:400]); sys.exit(1)
    rows += r['results']
    if not r.get('has_more'):
        break
    cursor = r['next_cursor']

out = []
for p in rows:
    P = p['properties']
    out.append({
        'id': p['id'],
        'nom': plain(P.get('Nom')),
        'statut': plain(P.get('Statut')),
        'company': plain(P.get('Company')),
        'expertise': plain(P.get('Expertise')),
        'sector': plain(P.get('Sector')),
        'location': plain(P.get('Location')),
        'lkd': plain(P.get('LKD')),
        'couleur': plain(P.get('Couleur')),
        'pch': plain(P.get('Point commun humain')),
        'notes': plain(P.get('Notes on the relationship')),
        'score': plain(P.get('How important they are')),
        'has_body': None,
    })

json.dump(out, open('pipeline/statut.json', 'w'), ensure_ascii=False, indent=1)
print('lignes totales :', len(out))
from collections import Counter
print(Counter(x['statut'] for x in out if x['statut']))
