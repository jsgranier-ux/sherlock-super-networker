import json,re,unicodedata
def sa(s):
    s=unicodedata.normalize('NFD',s or '');s=''.join(c for c in s if unicodedata.category(c)!='Mn')
    return s.lower()
VILLE=[('barcelona',['barcelona','catalonia','cataluna','sant cugat','badalona']),
 ('Paris',['paris','ile-de-france','boulogne','levallois','neuilly']),
 ('Bordeaux',['bordeaux','gironde']),('Marseille',['marseille','aix-en-provence']),
 ('Rochelle',['rochelle']),('Madrid',['madrid']),('London',['london','england','united kingdom']),
 ('SF',['san francisco','bay area','palo alto','menlo park','oakland']),
 ('US',['united states','new york','california','texas','atlanta','boston','miami','chicago','los angeles']),
 ('France',['france'])]
def ville(t):
    t=sa(t)
    for k,fr in VILLE:
        if any(f in t for f in fr): return 'Barcelona' if k=='barcelona' else k
    return None
EXP=[('CTO',['cto','chief technology','director tecnico','directeur technique']),
 ('CEO',['ceo','chief executive','president']),('COO',['coo','chief operating']),
 ('CMO',['cmo','chief marketing']),('CFO',['cfo','chief financial']),
 ('Founder',['founder','fondateur','fundador','cofound','co-found']),
 ('Investor',['investor','venture','vc ','partner @','business angel']),
 ('Recruteur',['recruit','talent acquisition','headhunt']),
 ('Growth',['growth','gtm engineer']),('Sales',['sales','business development','account executive','commercial']),
 ('Dev',['engineer','developer','developpeur','software','full-stack','fullstack']),
 ('Product',['product manager','head of product','product owner']),
 ('Design',['designer','design ']),('Data',['data scientist','data analyst','data engineer']),
 ('Content',['content','editor','journalist','redact']),
 ('Content Creator',['creator','influencer']),('Artist',['artist','artiste','stylist','photograph']),
 ('PR',['communication','public relations','relations presse','pr manager']),
 ('Legal',['lawyer','avocat','legal','juriste']),('Finance',['finance','analyst','banking','audit']),
 ('Project manager',['project manager','chef de projet','program manager']),
 ('Mentor',['coach','advisor','consultant','professor','professeur']),
 ('Connector',['community','event','partnership'])]
def expertise(t):
    t=sa(t)
    for k,fr in EXP:
        if any(f in t for f in fr): return k
    return None
SEC=[('AI',['ai ','artificial intelligence',' ia ','machine learning','llm']),
 ('VC',['venture capital','vc fund','investment fund']),('Saas',['saas','b2b software']),
 ('Hiring',['recruit','staffing','talent','hiring','ats']),
 ('Mobile apps',['mobile app','ios','android']),('IRL',['irl','events','community','meetup']),
 ('Content',['media','content','newsletter','podcast']),('Consumer',['consumer','d2c','ecommerce','e-commerce']),
 ('Tech',['tech','software','platform','engineering']),('Finance',['bank','fintech','insurance','assurance']),
 ('Retail',['retail','fashion','luxury','brand'])]
def secteur(t):
    t=sa(t)
    for k,fr in SEC:
        if any(f in t for f in fr): return k
    return None

rows=[l.rstrip('\n').split('\t') for l in open('pipeline/map.tsv') if l.strip()]
prof={}
for p in json.load(open('pipeline/profils_all.json')):
    u=(p.get('linkedinUrl') or '').rstrip('/').lower()
    prof[u]=p
    pi=(p.get('publicIdentifier') or '').lower()
    if pi: prof['id:'+pi]=p

out=[]
for pid,nom,score,url in rows:
    key=url.rstrip('/').lower()
    slug=key.rsplit('/',1)[-1].split('?')[0]
    p=prof.get(key) or prof.get('id:'+slug)
    if not p: out.append({'id':pid,'nom':nom,'score':score,'ok':False}); continue
    exp=(p.get('experience') or [])
    e=exp[0] if exp else {}
    head=p.get('headline') or ''
    blob=head+' '+(e.get('position') or '')+' '+(e.get('description') or '')+' '+(p.get('about') or '')
    out.append({'id':pid,'nom':nom,'score':score,'ok':True,
      'lnNom':f"{p.get('firstName') or ''} {p.get('lastName') or ''}".strip(),
      'head':head[:120],'poste':e.get('position'),
      'boite':e.get('companyName'),'boiteLn':e.get('companyLinkedinUrl'),
      'loc':(p.get('location') or {}).get('linkedinText'),
      'ville':ville((p.get('location') or {}).get('linkedinText') or ''),
      'expertise':expertise(blob),'secteur':secteur(blob),
      'about':(p.get('about') or '')[:400],
      'exps':[{'p':x.get('position'),'c':x.get('companyName'),'d':x.get('duration')} for x in exp[:4]],
      'edu':[x.get('schoolName') for x in (p.get('education') or [])[:2]],
      'foll':p.get('followerCount')})
json.dump(out,open('pipeline/enrich.json','w'),ensure_ascii=False,indent=1)
ko=[x for x in out if not x['ok']]
print(len(out),'lignes |',len(ko),'non appariees')
for x in ko[:10]: print('  KO',x['nom'])
