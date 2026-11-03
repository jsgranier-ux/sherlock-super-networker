import json
d=json.load(open('pipeline/enrich.json'))
out={}
for x in d:
    if not x.get('ok'): continue
    L=[]
    head=(x.get('head') or '').strip()
    if head and head!='--': L.append(f"**{head}**\n")
    ab=(x.get('about') or '').strip()
    if ab: L.append("## En quelques mots\n\n"+ab.replace('\n\n','\n')+"\n")
    exps=[e for e in x.get('exps') or [] if e.get('p')]
    if exps:
        L.append("## Parcours\n")
        for e in exps:
            d_=f" ({e['d']})" if e.get('d') else ""
            c=f" chez **{e['c']}**" if e.get('c') else ""
            L.append(f"- {e['p']}{c}{d_}")
        L.append("")
    edu=[e for e in (x.get('edu') or []) if e]
    if edu: L.append("## Formation\n\n"+", ".join(edu)+"\n")
    meta=[]
    if x.get('loc'): meta.append(f"Localisation LinkedIn : {x['loc']}")
    if x.get('foll'): meta.append(f"{x['foll']} abonnes")
    if meta: L.append("## Reperes\n\n"+" · ".join(meta)+"\n")
    L.append("---\n\n*Profil LinkedIn scrape le 2026-09-05. Recherche approfondie a faire pour les scores 4 et 5.*")
    body="\n".join(L).strip()
    if len(body)>60: out[x['id']]={'nom':x['nom'],'score':x['score'],'body':body}
json.dump(out,open('pipeline/bodies.json','w'),ensure_ascii=False,indent=1)
print(len(out),'corps de page generes')
for k,v in list(out.items())[:1]: print('---EXEMPLE---\n',v['nom'],'\n',v['body'][:500])
