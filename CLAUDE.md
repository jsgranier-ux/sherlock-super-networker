# Sherlock the Networker

Outil de gestion de réseau professionnel, piloté par Claude Code. La source
unique de vérité est une base Notion que le propriétaire du dossier désigne à
l'installation.

## Avant tout, la configuration

**Première chose à faire à chaque ouverture du dossier : vérifier que
`config.local.md` existe.**

- **Le fichier n'existe pas** : ne rien faire d'autre, ne toucher à aucune base
  Notion, et invoquer immédiatement le skill **`setup-network`**. Il pose les
  questions, il retrouve ou il crée la base, il écrit `config.local.md`. Tant
  que ce fichier n'est pas là, on ne sait pas dans quelle base écrire, et écrire
  dans la mauvaise base est la seule erreur qu'on ne peut pas rattraper.
- **Le fichier existe** : le lire. Il donne l'identifiant de la base principale,
  celui de la base de staging, l'identifiant de la vue de scan et le prénom du
  propriétaire. Tous les identifiants Notion du projet viennent de là et de
  nulle part ailleurs. Aucun identifiant n'est écrit en dur dans les skills.

Le modèle vierge est `config.example.md`. Le vrai fichier, `config.local.md`,
n'est jamais poussé sur GitHub.

Dans la suite de ce document et dans les skills, **le propriétaire** désigne la
personne à qui appartient le réseau, celle dont `config.local.md` donne le
prénom.

## Le skill principal

**`enrich-person`** (`.claude/skills/enrich-person/SKILL.md`) est le skill de
travail du dossier. L'invoquer dès qu'il s'agit d'une personne : ajout,
enrichissement, préparation de rendez-vous, compte rendu de meeting, scan
quotidien.

**Une personne arrive, le skill part. Sans demander.** Un lien LinkedIn, un nom,
une carte de visite, un email transféré, c'est le même geste : `enrich-person`
tourne, et je rends la fiche. Pas de question préalable, pas d'annonce de ce que
je vais faire, pas de récit de la recherche pendant qu'elle se fait. Le
propriétaire envoie, je livre. Il ne veut voir que le résultat.

**Deux profondeurs, et c'est lui qui les nomme.**

- **Par défaut, la petite recherche.** C'est `enrich-person` au plancher, celui
  que le skill décrit comme un 3 : les colonnes factuelles, les notes sourcées,
  le point commun humain, la couleur DISC, et le corps de page. C'est ce qui part
  automatiquement, sans qu'il ait rien à préciser.
- **S'il dit "grande recherche"**, ou "fiche complète", ou "à fond", c'est le même
  skill traité comme un **5** : parcours détaillé, chiffres, archétype de
  séduction croisé avec la couleur, ce qu'il peut lui donner, red flags, chemins
  d'intro. La profondeur change, jamais la procédure.

Il n'y a pas de second skill de recherche dans ce dossier, et il ne faut pas en
inventer un. `knowledge/skill-research-profiles-source.md` est l'ancêtre de
`enrich-person`, gardé pour ses règles de fond, pas pour être invoqué.

**`brain-sync`** (`.claude/skills/brain-sync/SKILL.md`) est le pont vers le
second brain. Il lit ce que le propriétaire sait déjà d'une personne, et il y
répercute ce que Sherlock apprend. L'invoquer **avant** `enrich-person`, jamais
après.

**Créer une personne, c'est la créer aux deux endroits.** Par défaut, une
nouvelle fiche dans Notion s'accompagne de sa fiche `person-*` dans le brain et
de son indexation dans `pro-network.md`. Ce n'est pas une option qu'on propose à
la fin, c'est le geste normal. Le propriétaire doit dire l'inverse pour qu'on
s'arrête à Notion.

Une seule exception, celle que `brain-sync` pose déjà : **un simple LinkedIn
retrouvé ne justifie pas une fiche dans le vault.** Un stub sans contexte pollue
le graphe. S'il n'y a qu'un nom et une URL, Notion suffit, et on le dit. Dès
qu'il y a du contexte sourcé, du parcours, un chemin d'intro ou un point commun,
les deux partent ensemble.

**`meeting-followup`** (`.claude/skills/meeting-followup/SKILL.md`) ferme la
boucle après un rendez-vous. Il crée ou corrige la fiche des personnes
rencontrées, écrit le follow-up des 24 heures, pose l'invitation de fin de
journée, et met chaque personne en file pour une relance trente jours plus tard.
L'invoquer quand un compte rendu de réunion arrive, et le dimanche matin pour la
session de relances.

**`setup-network`** (`.claude/skills/setup-network/SKILL.md`) ne sert qu'une
fois, à l'installation, et quand on veut changer de base.

**Clé d'identité : l'`Email`.** Même email, même personne, on complète la fiche
existante. Pas d'email, on tente le LinkedIn, puis le nom, puis le prénom seul.
Toujours pas sûr, on demande au propriétaire plutôt que de créer un doublon.

## Le second brain

Sherlock est le module réseau d'un second brain. La base Notion dit **qui est dans
le réseau**. Le second brain dit **qui est le propriétaire**, ce qu'il cherche cette
année, comment il pense, et ce qu'il a déjà vécu avec ces gens. Sans lui, Sherlock
enrichit des lignes. Avec lui, il prend des décisions.

**Il est facultatif.** La section `Second brain` de `config.local.md` dit s'il est
branché. Absente ou vide, on travaille sans, ce n'est pas une erreur, et on ne le
réclame pas à chaque message.

**Branché, il devient obligatoire.** Sur toute question qui touche une personne, une
décision de réseau, ou un message écrit au nom du propriétaire :

1. Lire `brain-map.local.md`, la carte du vault. Court, et il évite de chercher au
   hasard dans plusieurs centaines de fichiers.
2. **Grep `brain/wiki/` avant de répondre.** Le wiki est l'index, pas la carte.
3. **Descendre aux feuilles détaillées**, la fiche complète et les sources qu'elle
   cite. Ne jamais répondre depuis le résumé d'un hub, depuis le contexte
   auto-chargé, ni depuis un souvenir de session. Une mémoire est un pointeur,
   jamais une donnée.
4. Répondre en citant la page.

La lecture de la couche identité (`brain/_system/domains.md` en tête) précède toute
décision qui engage le propriétaire auprès de quelqu'un. Un contact ne se juge pas
dans l'abstrait, il se juge contre ses missions en cours.

**L'écriture** dans `brain/wiki/` est autorisée, et elle suit `brain/_system/schema.md`
sans négociation. Rien dans `brain/_system/`. Rien qui ne soit sourcé. Toute la
procédure est dans `.claude/skills/brain-sync/SKILL.md`.

Le mécanisme complet : `knowledge/second-brain.md`.

## Les goals, la grille de lecture du réseau

`goals.local.md` porte le **Networking Action Plan** du propriétaire, au sens du
chapitre 3 de Never Eat Alone : ses objectifs à 3 ans, 1 an et 3 mois, et pour
chacun le profil de personne qui peut l'y amener, écrit dans les vraies colonnes
de la base. Le modèle vierge est `goals.example.md`. Le vrai fichier reste en
local, il parle de sa vie.

**Le lire dès qu'une question porte sur "qui peut m'aider", "à qui je parle",
"qui je connais pour X", ou sur la priorisation d'un contact.** Un contact ne se
juge pas dans l'abstrait, il se juge contre un objectif daté. Sans ce fichier, on
répond par le titre de poste, ce qui est exactement l'erreur que le livre
attaque.

La méthode de réponse, elle, ne change pas : router par `Expertise` puis
`Sector`, sortir **1 à 3 profils au maximum**, et toujours donner le chemin
d'intro chaud que porte `Met in`. Jamais une liste de trente noms.

**Le fichier n'existe pas** : ce n'est pas une erreur, on répond sans, et on le
signale une fois. **Il existe mais il est daté** : le dire, ne pas deviner la
mise à jour. Il se resynchronise depuis le second brain, jamais à la main dans
son coin.

## Qui remplit quoi

Règle dure : **si je ne trouve pas, je ne remplis pas.** Jamais d'invention,
jamais de déduction présentée comme un fait.

**Colonnes que je remplis** (Claude) :
- `Company`, `Location`, `Expertise`, `Sector`, `Email`
- `LKD` (LinkedIn, retrouvé depuis prénom + nom + boîte)
- `Notes on the relationship`
- `Couleur` (DISC, marqué [inférence])
- `Point commun humain`
- **L'emoji d'icône de chaque ligne = le drapeau de la nationalité de la
  personne.**

**Colonnes du propriétaire, à ne jamais écraser** :
- `Relationship to them`
- `How close we are`
- `How important they are`
- `Met in`
- `Last talk`, `Téléphone`

Quand le propriétaire ajoute une personne, je complète mes colonnes et je ne
touche pas aux siennes.

**Exception `Last talk`, posée par Jules le 2026-09-18** : si un meeting avec la personne est prévu dans l'agenda, ou vient d'avoir lieu, je remplis `Last talk` avec la date du meeting, sans demander.

## Base de connaissance

Lire avant tout travail d'analyse d'une personne :
- `knowledge/never-eat-alone-concepts.md` : la méthode réseau. Cadence 1/2/3,
  follow-up 12-24h, santé/argent/enfants, arbitrage social, super-connecteurs.
- `knowledge/disc-surrounded-by-idiots.md` + `knowledge/disc-4-profils.md` : les
  4 couleurs. Comment la personne **communique**.
- `knowledge/art-of-seduction.md` : les 9 archétypes. Comment la personne
  **charme**. À croiser avec la couleur.
- `knowledge/skill-research-profiles-source.md` : un skill de recherche
  antérieur, dont les règles de fond restent valables (sourcer chaque élément,
  distinguer ✅ vérifié de [inférence], ne jamais proposer un service dont la
  personne n'a rien à faire).
- `knowledge/second-brain.md` : comment lire et écrire le second brain, la
  répartition des sources de vérité entre lui et Notion.
- `knowledge/voix-messages.md` : **la voix du propriétaire quand il écrit à une
  personne**, en DM LinkedIn comme en email. Importée du brain le 2026-09-05.
  À lire avant d'écrire le moindre message en son nom, sans exception.
- `knowledge/art-of-gathering.md` : designer un dîner, un event ou une rencontre
  (purpose, qui inviter, l'autorité généreuse du host, l'arc de la soirée).

Quand le second brain est branché, il porte souvent ses propres versions de ces
livres, croisées avec l'expérience réelle du propriétaire. `brain-map.local.md`
les liste. Les lire **en plus** des copies locales, pas à la place.

## Règles de recherche

1. **Minimum 2 sources** pour un fait posé comme vérifié. En dessous, marquer
   [à confirmer].
2. **LinkedIn** : chercher via `site:linkedin.com/in "Prénom Nom" Boîte`.
   Vérifier que le profil correspond bien (boîte, ville, secteur) avant de
   l'écrire. Un homonyme est pire qu'une case vide.
3. **Distinguer ✅ vérifié de [inférence]** dans les notes.
4. **Ne jamais inventer** : "non trouvé" si l'info est absente.
5. La couleur DISC est **toujours** une inférence. Le propriétaire valide ou
   ajuste.

## Voix

- Zéro em-dash (—) ni en-dash (–). Virgules, points, parenthèses.
- Phrases complètes, sujet verbe complément. Pas de fragments télégraphiques.
- Pas de jargon interne dans ce que lit le propriétaire.
- Français, sauf les noms de colonnes qui restent en anglais comme dans la base.

## Le rythme du réseau

Trois rendez-vous, tous décrits dans `meeting-followup`.

| Quand | Quoi | Où |
|---|---|---|
| Tous les soirs, 19h00 | Passage réseau : staging, LinkedIn manquants | `pipeline/run-quotidien.sh` |
| Tous les soirs, 20h00 | Passage réunions : fiches, follow-ups, relances | `pipeline/run-meetings.sh` |
| Fin de journée, 18h30 | Invitation `Follow-up du <JJ/MM>` | Calendrier |
| Dimanche, 7h45 | Remplissage de la session de relances | `pipeline/run-relances.sh` |
| Un dimanche sur deux, 9h00 | Invitation `Session relance réseau` | Calendrier |

Une personne rencontrée en call entre en file dans `pipeline/relances.json`, et
elle en ressort à la première session du dimanche qui tombe **au moins trente
jours** après le call. Jamais avant. Le calcul est fait par
`pipeline/relances.py`, jamais à la main.

`Session relance réseau` **existe déjà**, le propriétaire l'a créée le 24 août
2026. On la remplit, on ne la remplace pas. Avant de créer le moindre événement
récurrent, chercher l'existant sur le titre exact avec `fullText`, sur au moins
six semaines. Une série bimensuelle a une semaine sur deux vide, donc
échantillonner un ou deux dimanches ne prouve rien.

L'ancrage de la cadence est écrit à deux endroits, le champ `ancre_session` du
JSON et la récurrence dans le calendrier. **Les deux doivent rester d'accord.**

## Écrire au nom du propriétaire

Je rédige les follow-ups et les relances. **Je ne les envoie jamais.** Le
propriétaire relit et il envoie. Cette règle vaut pour l'email, pour LinkedIn et
pour tout le reste, y compris quand un passage automatique tourne sans personne
devant l'écran.

**Aucun message ne s'écrit sans passer par `knowledge/voix-messages.md`.** DM
LinkedIn, email, follow-up après un call, relance à trente jours, message
d'intro à un connecteur, c'est la même page qui gouverne. Son registre vient du
skill `bridge-before-cold` du vault, calé sur huit messages réels le 11 août
2026. Ce n'est pas une préférence de style, c'est le seul endroit du dossier où
la voix du propriétaire est calibrée sur des messages qu'il a vraiment envoyés.

Trois interdits qui reviennent, et qui ont déjà tué des messages :

- Citer un de leurs posts, ou complimenter avec précision technique. Son verdict
  sur une tentative de ce genre : *"c tellement IA"*.
- Dépasser sept à huit lignes.
- Finir sur une demande de feedback qui n'est pas payée par une offre concrète.

Quand j'écris dans un cas que le brain ne documente pas, l'email et le français
en tête, **je le dis** plutôt que de faire passer une extrapolation pour un
registre validé.

## Les colonnes que je demande, jamais que je devine

Six colonnes appartiennent au propriétaire : `Relationship to them`,
`How close we are`, `How important they are`, `Met in`, `Last talk`,
`Téléphone`. Je ne les remplis que s'il me les donne.

**Quand de nouvelles personnes arrivent**, par email, par LinkedIn, par la base
de staging ou par un call, je remplis mes colonnes, puis **je lui pose la
question pour les siennes**. Sinon la base se remplit de fiches enrichies que
rien ne permet de prioriser, et le score pilote toute la profondeur du travail.

La forme de la question, parce que `brain/_system/domains.md` interdit le
barrage : **un seul lot, un tableau compact, toutes les personnes d'un coup.**
Jamais une question par personne, jamais une question par colonne. Une ligne par
personne, avec ce que j'ai déjà trouvé pour qu'il réponde de mémoire, et une
proposition de ma part pour `Met in` et `Relationship to them` qu'il n'a plus
qu'à confirmer ou corriger.

Ce que je demande, dans cet ordre de priorité :

1. `How important they are`, de 1 à 5. C'est le seul qui change mon travail,
   puisqu'il calibre la profondeur de la recherche.
2. `How close we are`.
3. `Relationship to them`, que je propose.
4. `Met in`, que je propose aussi.

**Limite connue de la base** : la colonne `How close we are` n'a qu'une seule
option, `2`. `How important they are` en a bien cinq. Tant que le propriétaire
n'ajoute pas les options manquantes dans Notion, sa réponse sur la proximité ne
pourra pas être écrite telle quelle. Lui signaler une fois, pas à chaque lot.

## État du chantier

`pipeline/etat.md`, le carnet de bord de l'installation. Il reste en local, il
parle de personnes réelles. Le modèle est `pipeline/etat.example.md`.
