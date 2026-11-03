#!/usr/bin/env python3
"""Pousse des fiches completes dans Pro Network : proprietes, icone, et corps de page.

Entree : un JSON, liste d'objets
  {"id": "<page id>",
   "icon": "🇫🇷",                      (optionnel)
   "props": {"Couleur": "bleu", ...},   (optionnel, noms de colonnes Notion)
   "body": "## Qui c'est\n\nTexte..."}   (optionnel, markdown restreint)

Le corps est AJOUTE a la fin de la page, jamais substitue.
Markdown accepte : ## titre, paragraphes separes par une ligne vide,
listes a puces avec "- ", gras **texte**, liens [texte](url).

Usage : python3 pipeline/push_fiches.py pipeline/fiches_lot1.json
"""
import json, re, subprocess, sys, time, random
from collections import Counter

TOK = [l.split('=', 1)[1].strip() for l in open('.env') if l.startswith('NOTION_TOKEN=')][0]
H = {'Authorization': f'Bearer {TOK}', 'Notion-Version': '2022-06-28', 'Content-Type': 'application/json'}

# type de chaque colonne, pour construire le bon payload
SELECT = {'Couleur', 'Expertise', 'Sector', 'Location', 'Statut',
          'How close we are', 'How important they are', 'Relationship to them', 'Met in'}
RICH = {'Company', 'Notes on the relationship', 'Point commun humain'}
URL = {'LKD'}
EMAIL = {'Email'}
TITLE = {'Nom'}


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
            time.sleep(1.5 * (attempt + 1) + random.random()); continue
        return r
    return {'object': 'error', 'message': 'rate limit persistant'}


TOKENS = re.compile(r'\*\*(.+?)\*\*|\[(.+?)\]\((\S+?)\)')


def inline(txt):
    """Markdown inline -> rich_text Notion. Gere **gras** et [texte](url)."""
    out, pos = [], 0
    for m in TOKENS.finditer(txt):
        if m.start() > pos:
            out.append({'type': 'text', 'text': {'content': txt[pos:m.start()]}})
        if m.group(1) is not None:
            out.append({'type': 'text', 'text': {'content': m.group(1)},
                        'annotations': {'bold': True}})
        else:
            out.append({'type': 'text', 'text': {'content': m.group(2),
                                                 'link': {'url': m.group(3)}}})
        pos = m.end()
    if pos < len(txt):
        out.append({'type': 'text', 'text': {'content': txt[pos:]}})
    # Notion refuse un contenu de plus de 2000 caracteres par objet texte
    clipped = []
    for o in out:
        c = o['text']['content']
        while len(c) > 1900:
            head = dict(o); head['text'] = dict(o['text']); head['text']['content'] = c[:1900]
            clipped.append(head); c = c[1900:]
        o['text'] = dict(o['text']); o['text']['content'] = c
        if c:
            clipped.append(o)
    return clipped or [{'type': 'text', 'text': {'content': ''}}]


def to_blocks(md):
    blocks = []
    for raw in md.split('\n\n'):
        chunk = raw.strip('\n')
        if not chunk.strip():
            continue
        lines = [l for l in chunk.split('\n') if l.strip()]
        if all(l.lstrip().startswith('- ') for l in lines):
            for l in lines:
                blocks.append({'object': 'block', 'type': 'bulleted_list_item',
                               'bulleted_list_item': {'rich_text': inline(l.lstrip()[2:])}})
            continue
        for l in lines:
            if l.startswith('## '):
                blocks.append({'object': 'block', 'type': 'heading_2',
                               'heading_2': {'rich_text': inline(l[3:])}})
            elif l.lstrip().startswith('- '):
                blocks.append({'object': 'block', 'type': 'bulleted_list_item',
                               'bulleted_list_item': {'rich_text': inline(l.lstrip()[2:])}})
            else:
                blocks.append({'object': 'block', 'type': 'paragraph',
                               'paragraph': {'rich_text': inline(l)}})
    return blocks


def build_props(d):
    p = {}
    for k, v in d.items():
        if not v:
            continue
        if k in SELECT:
            p[k] = {'select': {'name': v}}
        elif k in URL:
            p[k] = {'url': v}
        elif k in EMAIL:
            p[k] = {'email': v}
        elif k in TITLE:
            p[k] = {'title': inline(v)}
        else:  # rich_text par defaut
            p[k] = {'rich_text': inline(v)}
    return p


def pousse(f):
    pid = f['id']
    payload = {}
    if f.get('props'):
        payload['properties'] = build_props(f['props'])
    if f.get('icon'):
        payload['icon'] = {'type': 'emoji', 'emoji': f['icon']}
    if payload:
        r = api('PATCH', f'/pages/{pid}', payload)
        if r.get('object') != 'page':
            print('PROPS KO', f.get('nom', pid), json.dumps(r)[:220], flush=True)
            return 'propsfail'
    if f.get('body'):
        blocks = to_blocks(f['body'])
        for i in range(0, len(blocks), 100):
            r = api('PATCH', f'/blocks/{pid}/children', {'children': blocks[i:i + 100]})
            if 'results' not in r:
                print('BODY KO', f.get('nom', pid), json.dumps(r)[:220], flush=True)
                return 'bodyfail'
    print('OK', f.get('nom', pid), flush=True)
    return 'ok'


if __name__ == '__main__':
    fiches = json.load(open(sys.argv[1]))
    res = [pousse(f) for f in fiches]
    print('\n', dict(Counter(res)))
