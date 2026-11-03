# -*- coding: utf-8 -*-
"""La taxonomie du reseau. Un seul endroit, importe par push-brain.py et index-domaines.py.

Regle : l'ordre compte. Le premier domaine qui matche gagne, donc le cercle personnel
passe avant les metiers, et les metiers precis avant les metiers generiques.
Ce que la donnee ne dit pas reste dans "Autres et a qualifier". C'est un trou de donnee,
pas un jugement.
"""
import re,unicodedata

def sansacc(s):
    s=unicodedata.normalize("NFD",s or "")
    return "".join(c for c in s if unicodedata.category(c)!="Mn")

def blob(r):
    return sansacc(" ".join([r.get("Notes on the relationship",""),r.get("Company",""),
                             r.get("Point commun humain",""),r.get("Expertise",""),
                             r.get("Sector","")]).lower())

# (domaine, secteurs Notion, expertises Notion, mots-cles, [(specialite, mots)])
# Le cercle personnel vit dans un fichier local, il nomme ses groupes d'amis.
# Absent, on prend le modele vierge : il ne matche rien, et c'est le bon defaut.
try:
    from domaines_perso_local import CERCLE
except ImportError:
    from domaines_perso_example import CERCLE

DOMAINES=[

CERCLE,

("Banque, finance et investissement",{"Finance","VC","Investor","BA"},
 {"Finance","Investor","Investor director","CFO"},
 ["private equity","investment bank","private bank","m&a","asset management","equity research",
  "fixed income","venture capital","corporate finance","audit","accounting","comptab","banque",
  "banking","investment analyst","credit analyst","esg analyst","loan","trading","broker",
  "goldman","rothschild","lazard","bnp","societe generale","natixis","credit agricole","julius baer",
  "blackstone","kkr","eurazeo","ardian","tikehau","amundi","morningstar","jp morgan","j.p. morgan",
  "ubs","deloitte","kpmg","pwc","directeur administratif & financier","hamilton lane","trispan",
  "headway capital","campion capital","360 capital","alphasights","national bank"],
 [("Private equity et venture",["private equity","venture capital","blackstone","kkr","eurazeo",
    "ardian","tikehau","hamilton lane","trispan","headway capital","360 capital","campion capital","fonds"]),
  ("Banque d'affaires et M&A",["investment bank","m&a","corporate finance","goldman","rothschild",
    "lazard","jp morgan","j.p. morgan","ubs"]),
  ("Banque privee et gestion d'actifs",["private bank","asset management","wealth","julius baer",
    "amundi","gestion"]),
  ("Credit, notation et analyse de marche",["credit analyst","morningstar","equity research",
    "fixed income","esg analyst","loan","trading","broker","investment analyst","risk"]),
  ("Audit, comptabilite et direction financiere",["audit","accounting","comptab","cfo",
    "directeur administratif & financier","controle de gestion"])]),

("IA, produit et tech",{"AI","Saas","Software","Tech","Data","Mobile apps"},
 {"CTO","Dev","Product","Data","Architect","CDO"},
 ["artificial intelligence","machine learning","physical ai"," ia ","llm","agentic","genai",
  "software engineer","developer","developpeur","product manager","product owner","head of product",
  "data scientist","data analyst","data engineer","analytics","integration architect","produit"],
 [("IA et machine learning",["artificial intelligence","machine learning","physical ai","llm",
    "agentic","genai"," ia "]),
  ("Ingenierie et developpement",["software engineer","developer","developpeur","engineer",
    "backend","frontend","integration architect"]),
  ("Produit",["product manager","product owner","head of product","produit","product"]),
  ("Data et analyse",["data scientist","data analyst","data engineer","analytics","business analyst"])]),

("IRL, communaute et evenementiel",{"IRL","Community"},{"Connector","Restaurants"},
 ["community","communaute","evenement","event","diner","dinner","meetup","gathering","loneliness",
  "solitude","irl","travel","voyage","surf","hospitality","fever","uefa","match services"],
 [("Voyage et experiences de groupe",["travel","voyage","surf","trip","tour","hospitality"]),
  ("Diners, rencontres et communaute",["diner","dinner","meetup","gathering","community","communaute"]),
  ("Rencontre et dating",["dating","swipe"]),
  ("Sport et spectacle",["uefa","match services","sport","stade"])]),

("Growth, marketing, contenu et marque",
 {"Content","Influence","B2B influence","Ads","OOH","Communication agency","Design Agency"},
 {"Growth","CMO","Content","Content Creator","Branding","PR","Ads","SEO","SEA","ASO","Creative",
  "Creative director","Design","Artist","Music","Cinema"},
 ["marketing","brand","growth","communication","content","creator","influence","publicite","media",
  "storytelling","dentsu","jung von matt","creative"],
 [("Growth et acquisition",["growth","acquisition","performance","seo","sea","ads","publicite"]),
  ("Contenu et creation",["content","creator","storytelling","redaction","video","podcast"]),
  ("Marque et communication",["brand","branding","communication","relations presse","dentsu",
    "jung von matt"]),
  ("Design et direction artistique",["design","creative","directeur artistique"])]),

("Luxe, mode, retail et grande consommation",{"Retail","Grooming","Consumer"},{"Retail"},
 ["luxury","luxe","fashion","mode","lvmh","kering","chanel","dior","hermes","cartier","richemont",
  "prada","miumiu","l'oreal","loreal","printemps","mytheresa","unilever","personal care","retail",
  "merchandising","parfum","capelli","matchless","backmarket","zhor","dainese","myntra"],
 [("Luxe et mode",["luxury","luxe","fashion","mode","lvmh","kering","chanel","dior","hermes",
    "prada","miumiu","printemps","mytheresa","capelli","matchless","parfum","zhor","dainese"]),
  ("Grande consommation",["unilever","l'oreal","loreal","personal care","consumer goods"]),
  ("Retail et distribution",["retail","merchandising","distribution","myntra","backmarket"])]),

("Achats, supply chain et operations",set(),set(),
 ["purchasing","procurement","buyer","achat","supply chain","logistique","approvisionnement",
  "sourcing","coupa","planning","fleet"],
 [("Achats et approvisionnement",["purchasing","procurement","buyer","achat","sourcing","coupa"]),
  ("Supply chain, planning et flotte",["supply chain","logistique","planning","fleet",
    "approvisionnement"])]),

("Industrie, energie, mobilite et aviation",set(),set(),
 ["energy","energie","equans","liebherr","lear corporation","renault","automobile","aviation",
  "aircraft","jetcraft","flix","avis budget","transport","mobilite","mecanicus","industrie",
  "manufacturing","yara"],
 [("Energie et industrie",["energy","energie","equans","liebherr","lear","yara","industrie",
    "manufacturing","mecanicus"]),
  ("Mobilite, transport et aviation",["aviation","aircraft","jetcraft","flix","avis budget",
    "transport","mobilite","automobile","renault"])]),

("Immobilier et construction",set(),set(),
 ["real estate","immobilier","immobiliare","lettings","landstones","construction","muse real estate"],
 []),

("Conseil et strategie",set(),{"Project manager","Chief of Staff"},
 ["consultant","consulting","conseil","mckinsey","bcg","bain","accenture","oliver wyman",
  "roland berger","kearney","capgemini","sia partners","wavestone","pmo","monitor deloitte",
  "strategy associate","strategy intern","client services","business analyst intern","3horizons"],
 []),

("Recrutement, RH et talent",{"Hiring"},{"Recruteur"},
 ["recruit","talent acquisition","headhunt","people ops","human resources","ressources humaines",
  "young talent"],[]),

("Ventes, business development et partenariats",set(),{"Sales","Head of revenue","Partnerships"},
 ["sales","business development","account executive","partnership","commercial","bizdev",
  "customer planning","trade analyst","client services representative"],[]),

("Sante, pharma et sciences du vivant",{"Pharmaceutic product"},set(),
 ["life science","pharma","sante","biotech","medical","tvm capital"],[]),

("Droit",set(),{"Legal"},
 ["legal","lawyer","juriste","avocat","law firm","counsel","supervisory"],[]),

("Institutions, secteur public et associations",set(),set(),
 ["italian trade agency","chambre de commerce","ministere","ambassade","ong","association",
  "united nations","commission europeenne","french tech mission"],[]),

("Etudiants et jeunes diplomes",{"School","Formation"},{"Dean"},
 ["mim student","msc in","bsc in","bachelor student","studente","student at","etudiant","etudiante",
  "graduate escp","graduated from escp","becario","stagista","intern ","apprenti","escp bsc",
  "escp business school mim","mif escp","third-year bachelor","dartmouth"],[]),

("Entrepreneurs et fondateurs",{"Startup","Unicorn"},
 {"Founder","Entrepreneur","CEO","COO","C-Role"},
 ["founder","fondateur","co-founder","cofondateur"," ceo","entrepreneur"],[]),
]

def domaine(r):
    sec=r.get("Sector",""); exp=r.get("Expertise",""); b=blob(r)
    for nom,secs,exps,mots,_ in DOMAINES:
        if sec and sec in secs: return nom
        if exp and exp in exps: return nom
    for nom,_,_,mots,_ in DOMAINES:
        if any(m in b for m in mots): return nom
    return "Autres et a qualifier"

def specialite(dom,r):
    b=blob(r)
    for nom,_,_,_,spes in DOMAINES:
        if nom!=dom: continue
        for lab,mots in spes:
            if any(m in b for m in mots): return lab
        return "Autres du domaine" if spes else ""
    return ""

ORDRE=[d[0] for d in DOMAINES]+["Autres et a qualifier"]
