# La méthode qui marche, écrite après avoir galéré

Écrit le 2026-09-05. À lire avant tout travail de masse sur la base. Ce document existe parce que la première session a perdu des heures à faire en série ce qui se fait en parallèle.

## La règle numéro un

**Ne jamais traiter les gens un par un quand ils sont plus de dix.**

Trois outils rendent le travail de masse possible. Les trois sont indispensables, il en manque un et tout redevient lent.

| Besoin | Le bon outil | Le mauvais réflexe |
|---|---|---|
| Trouver un profil LinkedIn | Apify, en lot | Une recherche web par personne |
| Récupérer le contenu d'un profil | Apify `linkedin-profile-scraper`, tableau d'URL, **un seul run** | L'acteur de recherche par nom, un run par personne |
| Écrire dans Notion | API REST avec le token d'intégration, en parallèle | Le connecteur MCP, un appel à la fois |

## 1. Apify

Token dans `.env`, clé `APIFY_TOKEN`. Plan Starter.

**Deux acteurs, deux usages différents.**

**a. On connaît l'URL du profil** → `harvestapi/linkedin-profile-scraper`
C'est le bon dans 90 % des cas. **Il accepte un tableau d'URL, donc un seul run pour tout le monde.** 183 profils en 4 minutes pour 0,73 $.

```json
{"profileScraperMode": "Profile details no email ($4 per 1k)",
 "urls": ["https://www.linkedin.com/in/xxx", "..."]}
```

Le `profileScraperMode` doit être **cette chaîne exacte**. Écrire `"Full"` renvoie `invalid-input`. C'est le piège qui a coûté un run pour rien.

**b. On ne connaît pas l'URL** → `harvestapi/linkedin-profile-search-by-name`
Un `firstName` et un `lastName` **par run**, donc un run par personne. 0,004 $ pièce. Le paralléliser à 8 threads, sinon c'est 20 minutes pour 50 personnes.

Cet acteur remonte jusqu'à 6 homonymes. **Toujours scorer les candidats** sur le nom exact, la ville et la boîte avant d'écrire. Sur un nom courant il y a dix homonymes, et un mauvais profil est pire qu'une case vide.

**Ce que le scrape donne** : `headline`, `about`, `experience[]` avec `position`, `companyName`, `companyLinkedinUrl`, `duration`, `description`, plus `education[]`, `location.linkedinText`, `followerCount`.
**Ce qu'il ne donne pas** : le site web de la boîte. Seulement sa page LinkedIn.

**Surveiller le budget.** Le compte a une limite mensuelle. Vérifier avant un gros run :
```bash
curl -s "https://api.apify.com/v2/users/me/limits?token=$APIFY_TOKEN"
```

## 2. Écrire dans Notion en parallèle

**Le token d'intégration change tout.** Il est dans `.env`, clé `NOTION_TOKEN`, il commence par `ntn_`. L'identifiant de la base va avec, clé `NOTION_DB_RESEAU`. Aucun script ne porte d'identifiant de base en dur, ils le lisent tous là.

Sans lui, on passe par le connecteur MCP : un appel outil par fiche, en série, environ 4 secondes pièce. 183 fiches font deux heures.
Avec lui, un script pousse tout en parallèle. Les mêmes 183 fiches prennent **deux minutes**.

**Ce n'est pas le nombre d'appels qui change, c'est le parallélisme.** Notion n'a aucun endpoint de mise à jour groupée, ni en MCP ni en REST. `update_page` prend un `page_id`. Une page de 500 lignes est un appel, 183 pages sont 183 appels, quoi qu'il arrive.

**Si le token doit être recréé** : il faut une intégration **interne**, pas publique. Une intégration publique donne un `client_id` et un secret OAuth, inutilisables directement. Sur `notion.so/my-integrations`, choisir Internal dès la création, puis partager la base avec l'intégration via `...` → Connexions.

### Les deux pièges qui font perdre une heure

**Le SSL de Python est cassé sur cette machine.** `urllib` renvoie `CERTIFICATE_VERIFY_FAILED` sur tout appel HTTPS. **Toujours passer par `curl` en sous-processus.** Vu sur Apify comme sur Notion.

```python
def api(method, path, body=None):
    cmd = ["curl", "-s", "--max-time", "60", "-X", method,
           "https://api.notion.com/v1" + path]
    for k, v in H.items():
        cmd += ["-H", f"{k}: {v}"]
    if body:
        cmd += ["--data-binary", "@-"]
    out = subprocess.run(cmd, input=json.dumps(body).encode() if body else None,
                         capture_output=True, timeout=90).stdout
    return json.loads(out.decode())
```

**L'API Notion plafonne à 3 requêtes par seconde.** À 10 workers, 114 appels sur 183 ont échoué **silencieusement**, en renvoyant un objet d'erreur qui ressemblait à une page vide. **3 workers maximum**, avec reprise sur `429` et une attente croissante. Et toujours vérifier que la réponse contient bien `object: page`, ne jamais supposer qu'un appel a réussi.

## 3. Les scripts, dans l'ordre d'usage

| Script | Ce qu'il fait |
|---|---|
| `etat_api.py` | Lit toute la base via l'API et écrit `etat_courant.json`. **À lancer en premier**, il donne les trous à combler. Pas de quota, contrairement au SQL du MCP. |
| `apify-linkedin.py` | Recherche par nom, 8 threads, avec scoring des homonymes. Sort `trouves.json` et `incertains.json`. |
| `extract.py` | Croise le scrape avec la base et sort `enrich.json`. |
| `gen.py` | Génère les corps de page en markdown dans `bodies.json`. |
| `push.py` | Pousse les corps de page en parallèle. **Saute les pages qui ont déjà du contenu**, donc relançable sans risque de doublon. |
| `push_props.py` | Pousse Company et Location. **N'écrase jamais une valeur existante.** |

## 4. Le quota de lecture du MCP Notion

`query_data_sources` en mode `sql` a une **limite de workspace** qui saute vite. Deux solutions :
- le mode `view`, sans quota,
- mieux, l'API REST avec le token, qui n'a aucun quota de ce type.

Depuis qu'on a le token, **toujours lire par l'API**.

## 5. Ce qui ne se mécanise pas

**Le mapping Expertise et Sector par mots-clés ne marche pas.** Essayé, raté. Des cas réels : une étudiante en relations publiques est sortie en « CTO », un General Manager d'une filiale est sorti en « Founder », quelqu'un qui fait du venture est sorti en secteur « Hiring ». Ces deux champs demandent de lire le `headline` et de juger.

**La couleur DISC et le point commun humain ne se mécanisent pas non plus.** Ils demandent de lire le profil entier. Les réserver aux scores 4 et 5.

## 6. Les corrections d'identité trouvées

Le scrape révèle des noms mal orthographiés dans la base. À corriger au passage et à signaler.

C'est plus fréquent qu'on ne croit : sur une fournée de 183 profils, huit noms étaient faux. Les deux cas qui reviennent, une lettre doublée ou avalée dans un nom étranger, et **le nom de la boîte pris pour le nom de famille** quand la personne s'est présentée par sa startup. Le second est le plus traître, parce que le nom faux a l'air d'un vrai nom.

La liste des corrections faites sur cette base est dans les notes locales, elle nomme de vraies personnes.

## 7. Le réflexe le plus rentable

Le scrape remonte les cofondateurs et les anciens employeurs. **Croiser systématiquement avec le reste de la base**, ça sort des liens que personne n'avait vus, et ce sont eux qui donnent les chemins d'intro chauds.

Les formes qui reviennent :

- Deux personnes de la base sont passées par **la même boîte**, à des époques différentes. Le plus ancien peut présenter le plus récent.
- Une personne est **ex-employée d'une boîte du réseau** dont le fondateur est déjà en base.
- Deux personnes travaillent **aujourd'hui dans la même boîte** sans que la base le dise.
- Un lien **hors travail**, colocataires, même promo, même ville, qui n'apparaît que dans le `about`.

Mentionner ces liens dans les deux fiches concernées. Un lien écrit d'un seul côté est un lien à moitié perdu.
