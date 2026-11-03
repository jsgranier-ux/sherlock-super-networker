import json,subprocess,time
TOK=[l.split('=',1)[1].strip() for l in open('.env') if l.startswith('NOTION_TOKEN=')][0]
DB=[l.split('=',1)[1].strip() for l in open('.env') if l.startswith('NOTION_DB_RESEAU=')][0]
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
    body={'page_size':100}
    if cur: body['start_cursor']=cur
    r=api('POST',f'/databases/{DB}/query',body)
    if 'results' not in r: print('ERR',str(r)[:300]); break
    rows+=r['results']
    if not r.get('has_more'): break
    cur=r['next_cursor']; time.sleep(0.4)
def txt(p,k):
    v=p.get(k,{})
    t=v.get('type')
    if t=='title': return ''.join(x['plain_text'] for x in v['title'])
    if t=='rich_text': return ''.join(x['plain_text'] for x in v['rich_text'])
    if t=='select': return (v['select'] or {}).get('name','')
    if t=='url': return v.get('url') or ''
    return ''
out=[{'id':p['id'].replace('-',''),'nom':txt(p['properties'],'Nom'),
      'comp':txt(p['properties'],'Company'),'loc':txt(p['properties'],'Location'),
      'exp':txt(p['properties'],'Expertise'),'sec':txt(p['properties'],'Sector'),
      'coul':txt(p['properties'],'Couleur'),'lkd':txt(p['properties'],'LKD'),
      'score':txt(p['properties'],'How important they are'),
      'icon':(p.get('icon') or {}).get('emoji','')} for p in rows]
json.dump(out,open('pipeline/etat_courant.json','w'),ensure_ascii=False,indent=1)
n=len(out)
print(f"{n} lignes")
for f,lab in (('comp','Company'),('loc','Location'),('exp','Expertise'),('sec','Sector'),('coul','Couleur'),('lkd','LKD'),('icon','drapeau')):
    print(f"  sans {lab:<10}: {sum(1 for x in out if not x[f])}")
