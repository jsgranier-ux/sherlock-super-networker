#!/usr/bin/env python3
"""Run rapide : remplit les tags d'une fournee de lignes depuis les profils Apify.

Company, Location, Expertise, Sector, Statut=Met, Relationship to them=Alumni,
et l'icone drapeau deduite du pays LinkedIn. Ne touche jamais Couleur ni
Point commun humain, qui demandent une lecture humaine.

Usage : python3 pipeline/tag_rapide.py [--dry]
Cible : les lignes SANS Statut qui ont un profil scrape.
"""
import json, re, subprocess, sys, time, random
from collections import Counter
from concurrent.futures import ThreadPoolExecutor

TOK = [l.split('=', 1)[1].strip() for l in open('.env') if l.startswith('NOTION_TOKEN=')][0]
H = {'Authorization': f'Bearer {TOK}', 'Notion-Version': '2022-06-28', 'Content-Type': 'application/json'}
DRY = '--dry' in sys.argv

VILLES = {
    'SF': ['san francisco', 'bay area', 'palo alto', 'menlo park', 'mountain view', 'berkeley'],
    'Barcelona': ['barcelona', 'barcelone', 'catalonia', 'cataluna', 'catalunya'],
    'Paris': ['paris', 'ile-de-france', 'île-de-france', 'boulogne', 'neuilly'],
    'Madrid': ['madrid'],
    'London': ['london'],
    'Bordeaux': ['bordeaux'], 'Marseille': ['marseille'], 'Rochelle': ['rochelle'],
    'Amsterdam': ['amsterdam', 'netherlands'],
    'Bruxelles': ['brussels', 'bruxelles', 'belgium', 'belgique'],
    'France': ['france'],
    'US': ['united states', 'new york', 'california', 'texas', 'boston', 'chicago',
           'los angeles', 'seattle', 'miami', 'austin', 'canada'],
}
ORDRE = ['SF', 'Barcelona', 'Paris', 'Madrid', 'London', 'Bordeaux', 'Marseille',
         'Rochelle', 'Amsterdam', 'Bruxelles', 'US', 'France']

DRAPEAUX = [
    ('france', '🇫🇷'), ('spain', '🇪🇸'), ('españa', '🇪🇸'), ('catalonia', '🇪🇸'),
    ('united kingdom', '🇬🇧'), ('england', '🇬🇧'), ('scotland', '🇬🇧'),
    ('united states', '🇺🇸'), ('italy', '🇮🇹'), ('germany', '🇩🇪'),
    ('netherlands', '🇳🇱'), ('belgium', '🇧🇪'), ('switzerland', '🇨🇭'),
    ('portugal', '🇵🇹'), ('ireland', '🇮🇪'), ('poland', '🇵🇱'), ('sweden', '🇸🇪'),
    ('denmark', '🇩🇰'), ('norway', '🇳🇴'), ('finland', '🇫🇮'), ('austria', '🇦🇹'),
    ('greece', '🇬🇷'), ('romania', '🇷🇴'), ('hungary', '🇭🇺'), ('czechia', '🇨🇿'),
    ('brazil', '🇧🇷'), ('mexico', '🇲🇽'), ('argentina', '🇦🇷'), ('chile', '🇨🇱'),
    ('colombia', '🇨🇴'), ('india', '🇮🇳'), ('singapore', '🇸🇬'), ('japan', '🇯🇵'),
    ('china', '🇨🇳'), ('hong kong', '🇭🇰'), ('australia', '🇦🇺'), ('canada', '🇨🇦'),
    ('morocco', '🇲🇦'), ('tunisia', '🇹🇳'), ('lebanon', '🇱🇧'), ('israel', '🇮🇱'),
    ('turkey', '🇹🇷'), ('lithuania', '🇱🇹'), ('ukraine', '🇺🇦'), ('luxembourg', '🇱🇺'),
]

# mot-cle du headline ou du poste -> (Expertise, Sector). Premier match gagne.
REGLES = [
    (r'\bco[- ]?founder|\bfounder\b|fondateu|cofondateu', 'Founder', None),
    (r'\bceo\b|chief executive', 'CEO', None),
    (r'\bcto\b|chief technolog', 'CTO', 'Tech'),
    (r'\bcfo\b|chief financial', 'CFO', 'Finance'),
    (r'\bcmo\b|chief marketing', 'CMO', None),
    (r'\bcoo\b|chief operating', 'COO', None),
    (r'recruit|talent acquisition|headhunt|chasseur de t', 'Recruteur', 'Hiring'),
    (r'\bm&a\b|investment bank|private equity|venture capital|\bvc\b|investor|investisseu',
     'Investor', 'VC'),
    (r'\bgrowth\b|acquisition', 'Growth', None),
    (r'data scien|data analy|data engineer|machine learning|\bai\b|intelligence artificielle',
     'Data', 'AI'),
    (r'software engineer|développeu|developer|backend|frontend|fullstack', 'Dev', 'Tech'),
    (r'product manager|product design|chef de produit|product owner', 'Product', None),
    (r'\bsales\b|business develop|account manager|commercial|vente', 'Sales', None),
    (r'market|communicat|brand|\bpr\b|relations presse', 'Branding', 'Communication agency'),
    (r'design|graphi|creative|direction artistique', 'Design', None),
    (r'\blegal\b|avocat|juriste|lawyer|droit', 'Legal', None),
    (r'consult|strategy|stratég', 'Project manager', 'Big companies'),
    (r'content creator|créateur de contenu|influenc', 'Content Creator', 'Content'),
    (r'student|étudiant|estudiante|graduate', None, 'School'),
    (r'teacher|professor|formateur|enseign', 'Mentor', 'Formation'),
    (r'finance|financ|audit|comptab', 'Finance', 'Finance'),
    (r'event|événement|evenement', 'Project manager', 'IRL'),
]


def ville(txt):
    t = (txt or '').lower()
    for v in ORDRE:
        if any(f in t for f in VILLES[v]):
            return v
    return None


def drapeau(txt):
    t = (txt or '').lower()
    for frag, emo in DRAPEAUX:
        if frag in t:
            return emo
    return None


def classe(p):
    """Retourne (expertise, sector) depuis le headline et le premier poste."""
    blob = ((p.get('headline') or '') + ' ' +
            ' '.join((e.get('poste') or '') + ' ' + (e.get('boite') or '')
                     for e in p.get('experience', [])[:2])).lower()
    exp = sec = None
    for pat, e, s in REGLES:
        if re.search(pat, blob):
            if e and not exp:
                exp = e
            if s and not sec:
                sec = s
            if exp and sec:
                break
    return exp, sec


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
profs = {p['id']: p for p in json.load(open('pipeline/profils_riches.json')) if p.get('id')}
cible = [gens[i] for i in gens if not gens[i]['statut'] and i in profs]
print(f'{len(cible)} lignes sans Statut avec un profil scrape', flush=True)


def bosse(g):
    p = profs[g['id']]
    props = {'Statut': {'select': {'name': 'Met'}},
             'Relationship to them': {'select': {'name': 'Alumni'}}}
    if not g['company'].strip() and p['experience']:
        b = p['experience'][0]['boite']
        if b:
            props['Company'] = {'rich_text': [{'type': 'text', 'text': {'content': b[:100]}}]}
    if not g['location'].strip():
        v = ville(p['location'])
        if v:
            props['Location'] = {'select': {'name': v}}
    e, s = classe(p)
    if not g['expertise'].strip() and e:
        props['Expertise'] = {'select': {'name': e}}
    if not g['sector'].strip() and s:
        props['Sector'] = {'select': {'name': s}}
    body = {'properties': props}
    d = drapeau(p['location'])
    if d:
        body['icon'] = {'type': 'emoji', 'emoji': d}
    if DRY:
        print('DRY', g['nom'][:24], '->', ', '.join(props), d or '', flush=True)
        return 'dry'
    r = api('PATCH', f"/pages/{g['id']}", body)
    if r.get('object') != 'page':
        print('KO', g['nom'][:24], str(r)[:140], flush=True)
        return 'ko'
    return 'ok'


with ThreadPoolExecutor(max_workers=4) as ex:
    res = list(ex.map(bosse, cible))
print('\n', dict(Counter(res)))
