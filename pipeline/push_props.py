#!/usr/bin/env python3
"""Pousse Company (avec lien) et Location en parallele, sans ecraser l'existant."""
import json, re, subprocess, sys, time, random
from concurrent.futures import ThreadPoolExecutor
from collections import Counter

TOK=[l.split('=',1)[1].strip() for l in open('.env') if l.startswith('NOTION_TOKEN=')][0]
H={'Authorization':f'Bearer {TOK}','Notion-Version':'2022-06-28','Content-Type':'application/json'}
VILLES={'Barcelona','Paris','Bordeaux','France','US','London','SF','Madrid','Marseille','Rochelle'}

def api(method,path,body=None):
    cmd=["curl","-s","--max-time","60","-X",method,"https://api.notion.com/v1"+path]
    for k,v in H.items(): cmd+=["-H",f"{k}: {v}"]
    if body: cmd+=["--data-binary","@-"]
    for attempt in range(6):
        try:
            out=subprocess.run(cmd,input=json.dumps(body).encode() if body else None,
                               capture_output=True,timeout=90).stdout
            r=json.loads(out.decode())
            if r.get('status')==429 or r.get('code')=='rate_limited':
                time.sleep(1.5*(attempt+1)+random.random()); continue
            return r
        except Exception:
            time.sleep(1.0*(attempt+1))
    return {'error':'rate limit persistant'}

def bosse(x):
    time.sleep(random.random()*0.4)
    if not x.get('ok'): return 'noprofile'
    pid=x['id']
    cur=api('GET',f'/pages/{pid}')
    if cur.get('object')!='page': return 'readfail'
    P=cur['properties']
    upd={}
    # Company : seulement si vide
    comp=P.get('Company',{}).get('rich_text') or []
    if not comp and x.get('boite'):
        b,ln=x['boite'],x.get('boiteLn')
        if ln:
            upd['Company']={'rich_text':[{'type':'text','text':{'content':b[:100],'link':{'url':ln}}}]}
        else:
            upd['Company']={'rich_text':[{'type':'text','text':{'content':b[:100]}}]}
    # Location : seulement si vide et mapping sur une option existante
    loc=P.get('Location',{}).get('select')
    if not loc and x.get('ville') in VILLES:
        upd['Location']={'select':{'name':x['ville']}}
    if not upd: return 'rien'
    r=api('PATCH',f'/pages/{pid}',{'properties':upd})
    if r.get('object')!='page': return 'writefail'
    print('OK',x['nom'],'|',' + '.join(upd),flush=True)
    return 'ok'

d=json.load(open('pipeline/enrich.json'))
with ThreadPoolExecutor(max_workers=3) as ex: res=list(ex.map(bosse,d))
print('\n',dict(Counter(res)))
