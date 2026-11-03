#!/usr/bin/env python3
"""Sort la base Meetings Notes et construit l'index personne -> reunions.

Sortie : pipeline/meetings.json      toutes les reunions, proprietes a plat
         pipeline/index_meetings.json  {nom normalise: [reunions]}
"""
import json, re, subprocess, sys, time, unicodedata
from collections import defaultdict

DB = [l.split('=', 1)[1].strip() for l in open('.env') if l.startswith('NOTION_DB_MEETINGS=')][0]
TOK = [l.split('=', 1)[1].strip() for l in open('.env') if l.startswith('NOTION_TOKEN=')][0]
H = {'Authorization': f'Bearer {TOK}', 'Notion-Version': '2022-06-28', 'Content-Type': 'application/json'}


def api(method, path, body=None):
    cmd = ["curl", "-s", "--max-time", "60", "-X", method, "https://api.notion.com/v1" + path]
    for k, v in H.items():
        cmd += ["-H", f"{k}: {v}"]
    if body:
        cmd += ["--data-binary", "@-"]
    for a in range(5):
        out = subprocess.run(cmd, input=json.dumps(body).encode() if body else None,
                             capture_output=True, timeout=90).stdout
        try:
            r = json.loads(out.decode())
        except Exception:
            time.sleep(1 + a); continue
        if r.get('status') == 429:
            time.sleep(1.5 * (a + 1)); continue
        return r
    return {}


def plain(p):
    if not p:
        return ''
    t = p.get('type')
    if t in ('rich_text', 'title'):
        return ''.join(x.get('plain_text', '') for x in p[t])
    if t == 'select':
        return (p[t] or {}).get('name', '')
    if t == 'multi_select':
        return ', '.join(o['name'] for o in p[t])
    if t == 'date':
        return (p[t] or {}).get('start', '') if p[t] else ''
    if t == 'people':
        return ', '.join(o.get('name', '') for o in p[t])
    if t in ('url', 'email', 'phone_number'):
        return p[t] or ''
    if t == 'relation':
        return ', '.join(o['id'] for o in p[t])
    return ''


def norm(s):
    s = unicodedata.normalize('NFKD', s or '').encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z ]', ' ', s).strip()


def main():
    rows, cur = [], None
    while True:
        b = {'page_size': 100}
        if cur:
            b['start_cursor'] = cur
        r = api('POST', f'/databases/{DB}/query', b)
        if 'results' not in r:
            print('ERREUR', json.dumps(r)[:400]); sys.exit(1)
        rows += r['results']
        if not r.get('has_more'):
            break
        cur = r['next_cursor']

    print('reunions :', len(rows))
    if rows:
        print('colonnes :', ', '.join(rows[0]['properties'].keys()))

    out = []
    for p in rows:
        P = p['properties']
        out.append({'id': p['id'], 'url': p['url'],
                    'props': {k: plain(v) for k, v in P.items()},
                    'created': p['created_time'][:10]})
    json.dump(out, open('pipeline/meetings.json', 'w'), ensure_ascii=False, indent=1)

    # index : on cherche chaque nom de Pro Network dans le titre et les champs texte
    gens = json.load(open('pipeline/statut.json'))
    idx = defaultdict(list)
    blobs = []
    for m in out:
        blobs.append((m, norm(' | '.join(str(v) for v in m['props'].values()))))
    for g in gens:
        n = norm(g['nom'])
        mots = [w for w in n.split() if len(w) > 3]
        if not mots:
            continue
        for m, blob in blobs:
            if all(w in blob for w in mots):
                titre = next((v for k, v in m['props'].items() if v and len(v) > 3), '')
                idx[g['id']].append({'titre': titre[:120], 'date': m['created'], 'url': m['url']})
    json.dump(idx, open('pipeline/index_meetings.json', 'w'), ensure_ascii=False, indent=1)
    print('personnes reliees a au moins une reunion :', len(idx))
    top = sorted(idx.items(), key=lambda kv: -len(kv[1]))[:15]
    par_id = {g['id']: g['nom'] for g in gens}
    for k, v in top:
        print(f"  {par_id.get(k,'?')[:30]:<30} {len(v)} reunions")


if __name__ == '__main__':
    main()
