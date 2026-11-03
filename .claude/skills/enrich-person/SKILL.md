---
name: enrich-person
description: Enrichit une personne dans la base Notion qui sert de source unique au réseau professionnel du propriétaire. Remplit tout ce qui est trouvable (Company, Location, Expertise, Sector, LinkedIn, Notes, Couleur DISC, Point commun humain, drapeau de nationalité), à une profondeur calibrée sur le score "How important they are". Invoquer quand le propriétaire ajoute une personne, dit "enrichis X", "fais la fiche de X", "j'ai rencontré X", "prep-moi pour X", ou quand le scan détecte de nouvelles lignes dans la base.
---

# enrich-person

Le skill de travail du dossier. Il écrit dans **une seule base**, celle que
`config.local.md` désigne.

## Avant tout travail de masse

Lire `pipeline/METHODE.md`. Il porte le comment : Apify en lot via le tableau
`urls`, écriture Notion par l'API REST avec le token interne, `curl` au lieu
d'`urllib` parce que le SSL de Python est cassé sur cette machine, et 3 workers
maximum à cause de la limite de 3 requêtes par seconde. Ne jamais traiter les
gens un par un au-delà de dix.

## La base

**Lire `config.local.md` avant toute écriture.** Il donne l'identifiant
`collection://` de la base principale, celui de la base de staging,
l'identifiant `view://` de la vue de scan, et le prénom du propriétaire.

**Si `config.local.md` n'existe pas, s'arrêter et invoquer le skill
`setup-network`.** Ne jamais deviner une base, ne jamais écrire dans la première
base de contacts trouvée dans l'espace de travail Notion.

Aucun identifiant Notion n'est écrit en dur dans ce fichier, c'est volontaire.

## Étape zéro : le second brain

Si `config.local.md` a une section **Second brain** remplie, **invoquer `brain-sync`
avant de chercher quoi que ce soit sur le web.** Le brain a peut-être déjà la
réponse, et il a certainement du contexte qu'aucune recherche ne rendra.

Ce qu'on en retire change le travail :

- **Une fiche `person-*` existe** : son contenu est acquis. On ne relance pas une
  recherche déjà faite, on comble le trou. Le LinkedIn, la boîte et le parcours sont
  souvent déjà là.
- **Le contact n'est pas froid** : le brain sait souvent qu'une intro existe, qu'un
  ami commun est dans le réseau, ou que la personne a déjà parlé du propriétaire
  publiquement. C'est l'information la plus chère du vault, et elle ne se trouve
  nulle part ailleurs.
- **Ce qu'il ne faut pas dire** : les fiches abouties portent une section de red
  flags. La lire avant d'écrire le moindre message.
- **Contre quelle mission cette personne compte** : les missions du propriétaire sont
  dans `brain-map.local.md`. Une personne qui n'en sert aucune, c'est une information
  utile, et on la dit plutôt que de poser une importance générique.

Pas de section Second brain, ou lien cassé : on continue sans, ce n'est pas une
erreur. On ne réclame pas un second brain à chaque message.

**Créer une personne, c'est la créer aux deux endroits.** Quand le brain est
branché, une nouvelle fiche Notion s'accompagne par défaut de sa fiche
`person-*` dans le vault et de son indexation dans `pro-network.md`. On invoque
`brain-sync`, partie 2, dans la foulée de l'écriture Notion. Ce n'est pas une
option qu'on propose à la fin, c'est le geste normal, et le propriétaire doit
dire l'inverse pour qu'on s'arrête à Notion.

L'exception vient de `brain-sync` : **un simple LinkedIn retrouvé ne justifie
pas une fiche dans le vault.** Un stub sans contexte pollue le graphe. S'il n'y a
qu'un nom et une URL, Notion suffit, et on le dit en une ligne. Dès qu'il y a du
contexte sourcé, du parcours, un chemin d'intro ou un point commun, les deux
partent ensemble.

## Partage des colonnes, non négociable

**Je remplis** : `Company`, `Location`, `Expertise`, `Sector`, `LKD`, `Email`,
`Notes on the relationship`, `Couleur`, `Point commun humain`, et **l'icône de
ligne = le drapeau de la nationalité de la personne**.

**Colonnes du propriétaire, je ne les écris jamais de moi-même** :
`Relationship to them`, `How close we are`, `How important they are`, `Met in`,
`Last talk`, `Téléphone`.

Exception : s'il me les dicte, je les écris. Mais je ne devine jamais.

**Exception `Last talk`, posée par Jules le 2026-09-18** : si un meeting avec la personne est prévu dans l'agenda, je remplis `Last talk` avec la date du meeting, sans demander. Une case
vide se voit et se corrige, un mauvais chiffre ne se voit jamais.

## Profondeur calibrée sur le score

**Plancher posé par Jules le 2026-09-05 : tout le monde vaut 3 au minimum, et le
score ne bloque jamais le travail.** Ne pas s'arrêter pour le demander, ne pas
attendre sa réponse. Il met les vrais scores lui-même, plus tard.

**Ce plancher inclut, pour toute personne, sans exception :**

1. Les colonnes factuelles : `Company`, `Location`, `Expertise`, `Sector`,
   `Email`, `LKD`, et le drapeau en icône.
2. `Notes on the relationship`, sourcée.
3. **`Point commun humain`.** Toujours cherché, toujours écrit. C'est la colonne
   qui transforme une ligne en conversation possible. Si rien ne se recoupe
   après recherche, écrire ce qui a été cherché et pourquoi ça n'a rien donné,
   plutôt que de laisser vide.
4. **`Couleur` DISC.** Toujours posée, toujours marquée [inférence], à partir de
   signaux observables : ton de ses publications, façon de parler en interview,
   choix de mots, rythme. Jules valide ou ajuste.
5. **Le corps de la page Notion.** Les colonnes ne suffisent pas. Voir la
   section "Le corps de la page" plus bas. C'est là que vit la recherche.

Le score module la **longueur**, jamais la présence de ces cinq blocs.

| Score | Effort | Ce que je produis |
|---|---|---|
| **5** | fiche complète | Encart activable en haut + toutes les colonnes + `Notes` en 3 à 4 phrases (le détail va dans le corps) + `Point commun humain` sourcé en 1 à 2 phrases + `Couleur` DISC + archétype de séduction + ce que le propriétaire peut lui donner |
| **4** | fiche solide | Toutes les colonnes + `Notes` de 3 à 5 lignes + `Point commun humain` si trouvable + `Couleur` |
| **3** | fiche standard | Colonnes factuelles + `Notes` de 2 à 3 lignes (rôle, boîte, un chiffre) |
| **2** | identification | Colonnes factuelles + `Notes` d'une ligne |
| **1** | identification | Colonnes factuelles seulement |
| **vide** | **traiter comme un 3** | Ne jamais bloquer. Poser la question à la fin, en un seul lot, sans attendre la réponse pour travailler |

**Si `How important they are` est vide** : faire la fiche complète au plancher 3,
puis lui demander ses colonnes à la fin, en un seul lot. La question ne précède
jamais le travail, elle le suit.

**Un seul lot, un tableau compact, toutes les personnes d'un coup.** Jamais une
question par personne, jamais une question par colonne.
`brain/_system/domains.md` est explicite là-dessus, règle 5 : des questions de
qualité, peu nombreuses, pas de barrage. Une ligne par personne, avec ce que
j'ai déjà trouvé, pour qu'il réponde de mémoire :

| Personne | Boîte | Vu où | Important 1-5 | Proche | Relation |
|---|---|---|---|---|---|
| <Nom> | <boîte> | <email, LinkedIn, call du JJ/MM> | ? | ? | <ma proposition> |

Par ordre de priorité : `How important they are` d'abord, le seul qui change mon
travail, puis `How close we are`, puis `Relationship to them` et `Met in` que je
**propose** et qu'il n'a plus qu'à confirmer ou corriger.

En passage automatique, sans personne devant l'écran, le lot part en
`PushNotification` et la recherche profonde attend sa réponse.

**Limite connue de la base** : `How close we are` n'a qu'une seule option, `2`,
là où `How important they are` en a cinq. Tant que les options manquantes ne
sont pas ajoutées dans Notion, sa réponse sur la proximité ne pourra pas être
écrite telle quelle. Le signaler une fois, pas à chaque lot.

## Quand le propriétaire envoie une URL LinkedIn

C'est le cas le plus fréquent, et il ne passe pas par la recherche.

**Ne jamais tenter de lire un profil LinkedIn avec `WebFetch`.** LinkedIn répond
`HTTP 999` sur toute lecture non authentifiée, sans exception. Une recherche web
sur le nom ne remonte que le titre du profil, ce qui ne suffit pas pour remplir
une fiche.

**Le profil se lit avec le pipeline Apify du dossier**, jeton `APIFY_TOKEN` dans
`.env`. Deux acteurs, et l'ordre compte.

1. **Quand on a l'URL, `harvestapi~linkedin-profile-scraper`.** C'est le bon
   outil, il prend les URL directement et il ne rate personne. Entrée :
   `{"urls": [...], "profileScraperMode": "Profile details no email ($4 per 1k)"}`.
   Le mode s'écrit en toutes lettres, prix compris, sinon l'acteur refuse.
2. **Quand on n'a que le nom, `harvestapi~linkedin-profile-search-by-name`**, en
   mode `Full`, avec `firstName` et `lastName`. Le code de référence est
   `pipeline/apify-full.py`. Environ 0,004 dollar par personne.

**Ne pas utiliser la recherche par nom quand l'URL est connue.** Épreuve faite le
2026-09-05 sur cinq profils dont l'URL était fournie : la recherche par nom en a
retrouvé trois sur cinq, et les deux manquants étaient les plus intéressants du
lot. Le scraper par URL les a sortis tous les deux du premier coup.

Ce que le mode `Full` remonte, et qui n'est trouvable nulle part ailleurs :
`headline`, `experience` complète avec les descriptions de poste que la personne
a écrites elle-même, `education`, `volunteering`, `languages`, `certifications`,
`followerCount`, et la localisation parsée.

**`volunteering` et les descriptions de poste sont les deux champs qui portent le
`Point commun humain`.** Le reste est du CV. Les lire avant de conclure qu'il n'y
a pas de point commun.

**Vérifier avant d'écrire** : le `publicIdentifier` retourné doit être identique
au slug de l'URL envoyée par le propriétaire. Un `strictSearch` sur un nom
courant peut remonter un homonyme. S'ils diffèrent, ne rien écrire et le dire.

## Trouver le LinkedIn : la méthode qui marche

**Format qui marche** :
```
site:linkedin.com/in "Prénom Nom" <boîte ou ville>
```

**Format qui ne marche pas** : `"Prénom Nom" LinkedIn <boîte>`. Il remonte les
pages entreprise, jamais les profils. Ne pas l'utiliser.

**Vérification avant d'écrire** : le profil doit recouper au moins **deux**
éléments connus (boîte, ville, secteur, poste). Sur un nom courant, il y a dix
homonymes. **Un homonyme est pire qu'une case vide.** Si ça ne recoupe pas, ne
rien écrire et le dire.

**Bonus** : la recherche remonte souvent les cofondateurs. Les noter, ils sont
fréquemment déjà dans la base. Croiser et le mentionner dans les notes des deux.

**Normaliser l'URL** : `https://www.linkedin.com/in/<slug>/`. Pas de `es.` ni
`fr.` ni `uk.`, pas de suffixe de langue.

## Le drapeau

Icône de ligne = **drapeau du pays de la ville où la personne vit**. Règle
simplifiée par le propriétaire le 2026-09-05 : on part de `Location`, point.
Barcelone donne 🇪🇸, Paris 🇫🇷, SF 🇺🇸.

Si `Location` est vide, **ne rien mettre**. Ne jamais déduire un pays d'un
patronyme seul : un nom allemand n'est pas une preuve.

Le script `pipeline/flags.py` fait ça tout seul, table `PAYS`. Il n'écrase
jamais une icône déjà posée, donc il est relançable sans risque. Ajouter une
ville manquante à la table plutôt que d'écrire l'icône à la main.

## Couleur DISC

Grille : `knowledge/disc-surrounded-by-idiots.md` et
`knowledge/disc-4-profils.md`.

Placer la personne sur deux axes à partir de signaux observables (ton de ses
posts, façon de parler en interview, choix de mots) :
- Extraverti + tâche = 🔴 **rouge**, moteur contrôle et temps. Aller droit au
  but, conviction, preuves.
- Extraverti + relation = 🟡 **jaune**, moteur reconnaissance. Énergie, big
  picture, gérer le suivi à sa place.
- Introverti + relation = 🟢 **vert**, moteur sécurité. Tempo lent, rassurer,
  lien d'abord.
- Introverti + tâche = 🔵 **bleu**, moteur exactitude. Faits, zéro hype, devoirs
  faits.

**Toujours une inférence.** Le noter dans les notes. Le propriétaire valide ou
ajuste.

Pour **tout score 4 ou 5**, croiser avec l'archétype de séduction
(`knowledge/art-of-seduction.md`) : la couleur dit comment elle **communique**,
l'archétype dit comment elle **charme**. Les deux ensemble donnent le levier.

### Ce qu'on écrit, et où

Trois sorties, à chaque fois :

1. Colonne `Couleur` : le mot seul, `rouge`, `jaune`, `vert` ou `bleu`.
2. Colonne `Point commun humain` : le pont réel avec Jules, sourcé sur le
   profil, jamais générique. Un fait qu'on peut citer, pas une catégorie.
3. Dans le corps de la page, un bloc `Lecture DISC & séduction` : un callout
   `Couleur : x · Archétype : y`, puis un paragraphe **Levier**, puis un
   paragraphe **Point commun**, puis la mention en gris que couleur et
   archétype sont des inférences à corriger après le premier vrai échange.

Le script `pipeline/push_assign.py` pousse les trois d'un coup, à partir de
fichiers `pipeline/assign/lotNN.json` de la forme
`{"nom", "coul", "arch", "pc", "lev"}`. Il n'ajoute le bloc qu'une fois.

### Ce qui fait un bon point commun

Ce qui marche, testé sur 69 fiches : une phrase que la personne a écrite
elle-même et qu'on peut lui citer, un fait vérifiable de son parcours, ou un
recoupement avec quelqu'un d'autre de la base. Le meilleur matériau se trouve
dans le `about` et les descriptions d'expériences, pas dans le titre du poste.

Trois angles qui sortent presque toujours quelque chose :
- **La thèse de Jules**, résultat fini plutôt qu'outil à configurer, et
  savoir-faire dans le produit. Beaucoup de fiches la passent sans le savoir.
- **Le métier de rassembler.** Événements, communautés, clubs, dîners. C'est le
  seul terrain où Jules a un avantage réel, et il y a une trentaine de gens de
  la base dessus.
- **Le pôle qu'il repousse**, le vrai et le donner. Founders Pledge, bénévolat,
  scoutisme, impact, marchés émergents. Quand c'est là, c'est le meilleur point
  d'accroche et personne ne l'attaque jamais.

Et ce qui ne marche pas : « tous les deux entrepreneurs », « tous les deux dans
la tech ». Si le point commun s'applique à cinquante personnes, il ne sert à
rien.

**Ne jamais inventer.** Si le profil est vide ou introuvable, laisser les trois
colonnes vides et le dire au propriétaire. Une couleur sortie de rien est pire
qu'une case vide, parce qu'elle sera utilisée en confiance.

## La couche Never Eat Alone

Référence : `knowledge/never-eat-alone-concepts.md`.

Ce qui doit transparaître dans une fiche de score 4 ou 5 :

1. **Le point commun humain** (chapitre 7). Pas le CV. Ce qui l'anime hors
   travail, une galère qu'elle raconte elle-même, un point de contact réel avec
   le propriétaire. Nommé explicitement et sourcé. Si introuvable, l'écrire et
   interdire le bluff.
2. **Ce que le propriétaire peut lui donner** (chapitre 18). Vérifier si ça
   touche **santé, argent ou enfants**, les trois seuls leviers qui créent de la
   loyauté durable. Et surtout : **ne jamais proposer un service dont la
   personne n'a rien à faire.** Proposer une analyse de contenu LinkedIn à
   quelqu'un qui poste une fois par mois, c'est le genre d'erreur qui discrédite
   tout le reste de la fiche.
3. **Le statut de connecteur** (chapitre 15). Restaurateurs, recruteurs,
   lobbyistes, levée de fonds, RP, politiques, journalistes, organisateurs
   d'événements. Si la personne en est, mettre `Expertise = Connector` et le dire
   dans les notes. Un connecteur est un nœud, pas une ligne.
4. **La cadence** (chapitre 20). Le score 1 à 5 se lit comme la note de ping de
   Ferrazzi croisée avec `Last talk` : un 5 se recontacte tous les mois, un 3 par
   trimestre, un 1 une fois par an.

## L'encart activable, tout en haut de la page

**Obligatoire sur toute fiche, à chaque recherche, petite ou grande.** Demandé par
Jules le 2026-09-15 : avant un call, il lit l'encart en trente secondes, pas la
recherche. La grande recherche reste intégrale, **en dessous**. L'encart est le
premier bloc de la page, au-dessus de tout le reste, H3 meeting compris
(`insert_content` en position `start`).

Le format, sans variation :

```
<callout icon="🟡" color="yellow_bg">
	**🎨 Couleur : <couleur>** · Comment lui parler : <une phrase>
	**💘 Séduction : <archétype>** · Pour lui plaire : <une phrase, ce que Jules doit faire>
	**🏢 Ce qu'il fait** : <une phrase sur sa boîte, et client ou concurrent de Kalent>
	**🤝 Nos points communs**
	- <une ligne>
	- <une ligne>
	**🎯 L'angle à prendre** : <une phrase, l'angle de la conversation>
	**🚫 À éviter** : <une phrase, le red flag principal>
	<details>
	<summary>❓ Questions à lui poser</summary>
		1. <question courte>
	</details>
</callout>
---
```

- L'icône et la couleur du callout suivent la couleur DISC : 🔴 `red_bg`, 🟡
  `yellow_bg`, 🟢 `green_bg`, 🔵 `blue_bg`.
- **Une phrase par ligne, pas deux.** Deux à trois points communs, pas plus.
  Cinq à sept questions, courtes, dans l'ordre où Jules les poserait, repliées
  dans le toggle.
- **La ligne "Ce qu'il fait" dit toujours si la boîte est un client possible de
  Kalent, un concurrent, ou ni l'un ni l'autre.** Kalent n'a qu'un pivot depuis
  le 2026-09-15 : le B2B, vendre de la donnée de sourcing et de recrutement en
  API aux plateformes (agents IA de recrutement, ATS, job boards, plateformes
  RH), comme Crustdata. Tout vendeur de données de profils en API est un
  concurrent direct, jamais un fournisseur à tester. Kalent ne vend pas de
  signaux go-to-market.
- Si Jules a déjà écrit ses questions dans le H3 meeting, ne pas les répéter.

**Les colonnes restent courtes, c'est l'encart et le corps qui portent le
détail** : `Point commun humain` en une à deux phrases, `Notes on the
relationship` en trois à quatre phrases. Jules a trouvé qu'elles "mettaient
trop de choses".

## Le corps de la page

Une fiche Notion n'est pas une ligne de tableau. Les colonnes servent à filtrer,
**le corps sert à préparer une conversation**. Toute personne enrichie reçoit un
corps de page, écrit avec `update_page` en commande `insert_content`.

Le gabarit, dans cet ordre :

```
## Qui c'est
Trois à six lignes. Rôle exact, boite, ce qu'elle fait vraiment, les chiffres
publics quand il y en a. Chaque fait porte sa source entre parenthèses.

## Parcours
Les étapes qui expliquent où elle en est, pas le CV complet. Ce qui a été vendu,
arrêté, levé, raté.

## Comment elle communique
La Couleur DISC et ce qu'elle implique concrètement pour un premier message.
Marquée [inférence], avec les signaux qui l'appuient.

## Le pont avec Jules
Le point commun humain, développé. Les gens de la base qui la connaissent ou qui
travaillent au même endroit, nommés. Le chemin d'intro chaud s'il existe.

## Ce que Jules peut lui apporter
Never Eat Alone, chapitre 1 : on donne avant de demander. Une chose concrète,
pas un service générique.

## Sources
Les liens, en liste.
```

Deux règles qui ne bougent pas : **ne rien écrire dans le corps qui ne soit
sourcé**, et **ne jamais écraser un corps existant**. On insère à la fin, on ne
remplace pas.

## Écriture

- Zéro em-dash (—) ni en-dash (–). Virgules, points, parenthèses.
- Phrases complètes, sujet verbe complément. Jamais de fragments télégraphiques.
- Pas de jargon interne dans ce que lit le propriétaire. Ni "l'ask", ni "le
  terrain", ni les numéros de chapitres en abrégé.
- La clarté avant la brièveté. Deux phrases lisibles valent mieux qu'une ligne
  cryptique. Une fiche qu'il faut relire trois fois ne sert à rien.

## Règles dures

1. **Ne jamais inventer.** "Non trouvé" si l'info est absente.
2. **Deux sources minimum** pour un fait posé comme vérifié. En dessous, écrire
   [à confirmer].
3. **Distinguer le vérifié de l'inféré** dans les notes.
4. **Ne jamais écraser une colonne du propriétaire.**
5. **Vérifier le doublon avant de créer une ligne.** Une base de réseau contient
   toujours des orthographes approximatives, une consonne doublée en trop, un H
   oublié. Chercher sur le prénom seul avant de conclure à une absence.
6. **Corriger l'orthographe d'un nom** quand la recherche établit la bonne, et le
   signaler dans les notes.
7. **Reddit est inaccessible**, ne pas tenter.
8. **Les profils LinkedIn personnels sont souvent protégés.** Compenser avec ce
   qui est public ailleurs.

## L'email est la clé d'identité

`Email` est **la** clé pour savoir si une personne est déjà dans la base. Pas le
nom, qui est mal orthographié une fois sur dix.

**Procédure d'appariement, dans cet ordre :**

1. **Email identique** → c'est la même personne. Compléter la fiche existante, ne
   jamais créer de doublon.
2. **Pas d'email, mais URL LinkedIn identique** → même personne.
3. **Pas d'email ni de LinkedIn** → chercher sur le nom, puis sur le **prénom
   seul**, puis sur la boîte. Une recherche exacte qui ne trouve rien ne prouve
   rien, l'orthographe stockée est peut-être fausse.
4. **Toujours pas sûr** → **ne pas créer, ne pas fusionner. Demander.** Un
   doublon silencieux coûte plus cher qu'une question.

Quand un email arrive pour quelqu'un qui n'en avait pas, l'écrire. C'est ce qui
rend les appariements suivants fiables.

## La file d'attente, la base de staging

Facultative, présente seulement si `config.local.md` en déclare une. C'est là que
les nouvelles personnes sont déposées, par un automatisme ou à la main, avant
d'entrer dans la base principale.

Colonnes : `Nom`, `E-mail`, `URL`, `How close we are`, `How important they are`.

**Cycle de traitement, pour chaque ligne :**

1. **Chercher le doublon dans la base principale**, par `E-mail` d'abord, puis
   URL, puis nom, puis prénom seul.
2. **Si elle existe déjà** : compléter la fiche existante avec ce que le staging
   apporte de neuf (email, URL, score s'il a été mis). Ne pas créer de seconde
   ligne.
3. **Si elle est nouvelle** : créer la ligne dans la base principale, reporter
   `Nom`, `Email`, `LKD` (depuis `URL` si c'est un LinkedIn), et les deux
   colonnes de jugement si elles sont renseignées.
4. **Trouver le LinkedIn** s'il manque.
5. **Ne retirer la ligne du staging qu'une fois qu'elle est bien dans la base
   principale.** Vérifier avant de supprimer. Une ligne perdue entre les deux
   bases est perdue pour de bon.

**Ne jamais refaire une recherche déjà faite.** Si `LKD` est déjà rempli, on ne
recherche pas. Si une recherche a échoué, le noter dans
`pipeline/linkedin-introuvables.txt` pour ne pas la relancer tous les jours.

## Routine quotidienne

Une fois par jour, quand l'ordinateur est ouvert :

1. Lire la base principale en **mode `view`**, sur l'identifiant `view://` de
   `config.local.md`. Ce mode n'a pas de quota, contrairement au SQL.
2. Écrire l'instantané dans `pipeline/instantane-courant.json`.
3. Lancer `python3 pipeline/diff-instantane.py`.
4. Traiter les **nouvelles** lignes en priorité, puis les incomplètes par score
   décroissant.
5. `python3 pipeline/diff-instantane.py --promote` une fois le lot traité.
6. Ne notifier le propriétaire que s'il y a une décision à prendre : un score
   manquant sur une nouvelle personne, ou un appariement douteux. Pas de
   notification pour dire que tout va bien.

## Enrichir depuis un compte rendu de meeting

Déclencheur : le propriétaire envoie le compte rendu d'un rendez-vous, ou
celui-ci arrive automatiquement.

1. **Identifier la personne** par email, sinon par la procédure d'appariement
   ci-dessus.
2. **Ne pas écraser `Notes on the relationship`.** Le compte rendu va dans le
   **corps de la page**, sous un titre daté :

```
### 🗓️ Meeting du <AAAA-MM-JJ>

**Résumé**
<le compte rendu tel qu'il a été envoyé>

**Ce que chacun s'est engagé à faire**
- <Propriétaire> : ...
- <Nom> : ...

**Follow-up à envoyer dans les 24h**
<le message, en texte brut, prêt à copier-coller>
```

Le meeting le plus récent en haut.

3. **Écrire le follow-up sans qu'on le demande.** Fenêtre de 12 à 24 heures
   (Never Eat Alone, chapitre 13). Il commence par un remerciement court,
   reprend **un moment précis** de la conversation, redit **en premier** ce que
   le propriétaire va faire pour l'autre avec un délai, remercie nommément celui
   qui a fait l'intro, et se termine sur une porte ouverte concrète. Jamais un
   résumé générique du call.

4. **Calibrer le ton sur la couleur** : 🔴 rouge, très court, le livrable et la
   date. 🟢 vert, plus chaleureux, on ne pousse à rien. 🟡 jaune, enthousiaste,
   on renvoie l'énergie. 🔵 bleu, précis, on récapitule proprement.

5. **Voix du message** : lire `knowledge/voix-messages.md` avant d'écrire. C'est
   le registre calibré du propriétaire, importé du skill `bridge-before-cold` du
   vault et calé sur huit messages réels le 11 août 2026. Il gouverne le DM
   LinkedIn, l'email, le follow-up et la relance, sans exception. Le résumé, qui
   ne dispense pas de le lire : mots simples, phrases courtes, texte brut sans
   liste ni blockquote, sept à huit lignes maximum, `:)` et `!` assumés avec une
   espace avant, zéro em-dash, l'offre concrète avant la demande. On ne cite pas
   ses posts et on ne complimente pas avec précision technique, c'est l'erreur
   qui lui a fait dire *"c tellement IA"*.

6. `Last talk` : l'écrire soi-même avec la date du meeting (règle de Jules du
   2026-09-18, voir plus haut).

7. **Répercuter dans le second brain**, s'il est branché. Un meeting est
   exactement le genre d'information que le brain doit garder, et Notion n'est pas
   fait pour le détail long. Invoquer `brain-sync` : il crée une page `source-*`
   avec le compte rendu, ajoute une puce datée sous `## Interactions récentes` de
   la fiche `person-*`, et met le hub réseau à jour. Ne pas recopier le compte
   rendu dans les deux endroits, Notion garde le résumé et le brain garde le
   détail.

## Détection des nouvelles lignes

`pipeline/diff-instantane.py` compare l'instantané courant à la référence
(`pipeline/instantane-reference.json`) et sort les lignes ajoutées, disparues,
sans score et incomplètes.

Une ligne est à traiter si elle remplit un de ces cas :
- elle n'était pas dans l'instantané précédent ;
- `LKD` est vide ;
- `Notes on the relationship` est vide ;
- `Company` est vide.

**Attention au quota** : la lecture SQL de Notion (`query_data_sources` en mode
`sql`) a une limite d'espace de travail qui se prend vite. Le mode `view` n'a
pas de quota. Utiliser le mode `view` pour les scans réguliers, et garder le SQL
pour les questions ponctuelles.

## Sortie en chat

Court, jamais une copie de la fiche :

```
<Nom> enrichi

Trouvé : LinkedIn ✅ / boîte ✅ / point commun ❌ non trouvé
Couleur [inférence] : <couleur>
Ce que tu peux lui donner : <une ligne, ou "rien d'évident pour l'instant">
À confirmer par toi : <ce que je n'ai pas pu établir>
```
