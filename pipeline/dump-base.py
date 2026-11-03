# -*- coding: utf-8 -*-
"""Dump complet de Pro Network dans pipeline/base_full.json (API, pas de quota MCP)."""
import json,subprocess,time,os
ICI=os.path.dirname(os.path.abspath(__file__)); RACINE=os.path.dirname(ICI)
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
rows=[];cur=None
while True:
    b={'page_size':100}
    if cur: b['start_cursor']=cur
    r=api('POST',f'/databases/{DB}/query',b)
    if 'results' not in r: print('ERR',str(r)[:300]); break
    rows+=r['results']
    if not r.get('has_more'): break
    cur=r['next_cursor']; time.sleep(0.35)
def v(p,k):
    x=p.get(k,{}); t=x.get('type')
    if t=='title': return ''.join(y['plain_text'] for y in x['title'])
    if t=='rich_text': return ''.join(y['plain_text'] for y in x['rich_text'])
    if t=='select': return (x['select'] or {}).get('name','')
    if t=='url': return x.get('url') or ''
    if t=='email': return x.get('email') or ''
    if t=='date': return ((x.get('date') or {}).get('start') or '')
    return ''
CH=['Nom','Company','Location','Expertise','Sector','Couleur','LKD','Email','Met in','Statut',
    'Relationship to them','How important they are','How close we are','Last talk',
    'Notes on the relationship','Point commun humain']
out=[]
for p in rows:
    d={'id':p['id'],'url':p['url'],'icon':(p.get('icon') or {}).get('emoji','')}
    for c in CH: d[c]=v(p['properties'],c)
    out.append(d)
json.dump(out,open(os.path.join(ICI,'base_full.json'),'w'),ensure_ascii=False,indent=1)
print(len(out),"lignes dumpees")
