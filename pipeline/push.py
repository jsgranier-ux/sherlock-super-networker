#!/usr/bin/env python3
"""Pousse les corps de page dans Notion, en parallele, via l'API REST."""
import json, os, re, sys, subprocess
from concurrent.futures import ThreadPoolExecutor

TOK=[l.split('=',1)[1].strip() for l in open('.env') if l.startswith('NOTION_TOKEN=')][0]
H={'Authorization':f'Bearer {TOK}','Notion-Version':'2022-06-28','Content-Type':'application/json'}

def api(method,path,body=None):
    cmd=["curl","-s","--max-time","60","-X",method,"https://api.notion.com/v1"+path]
    for k,v in H.items(): cmd+=["-H",f"{k}: {v}"]
    if body: cmd+=["--data-binary","@-"]
    try:
        out=subprocess.run(cmd,input=json.dumps(body).encode() if body else None,
                           capture_output=True,timeout=90).stdout
        return json.loads(out.decode())
    except Exception as e: return {'error':str(e)[:200]}

def rt(txt):
    """markdown gras -> rich_text Notion"""
    out=[]
    for i,part in enumerate(re.split(r'\*\*(.+?)\*\*',txt)):
        if not part: continue
        out.append({'type':'text','text':{'content':part[:1900]},
                    'annotations':{'bold':i%2==1}})
    return out or [{'type':'text','text':{'content':''}}]

def blocks(md):
    b=[]
    for line in md.split('\n'):
        s=line.strip()
        if not s: continue
        if s=='---': b.append({'object':'block','type':'divider','divider':{}}); continue
        if s.startswith('## '):
            b.append({'object':'block','type':'heading_2','heading_2':{'rich_text':rt(s[3:])}})
        elif s.startswith('- '):
            b.append({'object':'block','type':'bulleted_list_item','bulleted_list_item':{'rich_text':rt(s[2:])}})
        elif s.startswith('*') and s.endswith('*') and not s.startswith('**'):
            b.append({'object':'block','type':'paragraph','paragraph':{'rich_text':[{'type':'text','text':{'content':s.strip('*')[:1900]},'annotations':{'italic':True}}]}})
        else:
            b.append({'object':'block','type':'paragraph','paragraph':{'rich_text':rt(s)}})
    return b[:95]

def bosse(item):
    pid,v=item
    ex=api('GET',f'/blocks/{pid}/children?page_size=3')
    if ex.get('results'):
        return ('skip',v['nom'])
    r=api('PATCH',f'/blocks/{pid}/children',{'children':blocks(v['body'])})
    if r.get('error'): return ('err',f"{v['nom']} :: {r['error'][:120]}")
    print('OK',v['nom'],flush=True)
    return ('ok',v['nom'])

d=json.load(open('pipeline/bodies.json'))
items=list(d.items())
if len(sys.argv)>1 and sys.argv[1]=='--test': items=items[:3]
with ThreadPoolExecutor(max_workers=10) as ex: res=list(ex.map(bosse,items))
from collections import Counter
c=Counter(k for k,_ in res)
print('\n',dict(c))
for k,v in res:
    if k=='err': print('ERREUR',v)
