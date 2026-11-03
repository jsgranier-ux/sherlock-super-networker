# Sherlock, the Super Networker

Un agent de gestion de réseau professionnel, qui tourne dans Claude Code et qui
écrit dans une base Notion.

Il fait trois choses. Il **enrichit** chaque personne de la base, en retrouvant
sa boîte, son LinkedIn, son secteur et ce qui la rend intéressante. Il **prépare**
les rendez-vous, en donnant le profil de communication de la personne et ce qu'on
peut lui apporter. Il **écrit les follow-up** après un meeting, dans la fenêtre
de 24 heures où ils comptent encore.

La méthode vient de quatre livres, distillés dans `knowledge/` :

- *Never Eat Alone* (Keith Ferrazzi) pour la stratégie de réseau.
- *Surrounded by Idiots* (Thomas Erikson) pour lire les profils de communication DISC.
- *The Art of Seduction* (Robert Greene) pour les archétypes.
- *The Art of Gathering* (Priya Parker) pour designer les dîners et les rencontres.

Les notes sont des synthèses. Les livres eux-mêmes ne sont pas dans le repo.

## Installation

```bash
git clone https://github.com/jules830/sherlock-super-networker.git
cd sherlock-super-networker
claude
```

Puis, dans Claude Code :

```
/setup-network
```

Le skill pose les questions, retrouve ou crée la base Notion avec les bonnes
colonnes, et écrit `config.local.md`. Il ne touche à rien avant d'avoir eu ta
confirmation sur la base à utiliser.

**Prérequis** : Claude Code, et le connecteur Notion activé dans Claude.
Facultatif, un compte Apify si tu veux faire de la recherche LinkedIn en masse.

## Ce qui n'est pas dans le repo

Le repo contient la méthode, pas les données. Ces fichiers restent en local et
sont ignorés par git :

| Fichier | Ce que c'est |
|---|---|
| `config.local.md` | Les identifiants Notion de ton installation. Modèle : `config.example.md`. |
| `brain-map.local.md` | La carte de ton second brain, si tu en branches un. Modèle : `brain-map.example.md`. |
| `brain` | Le lien symbolique vers le vault du second brain. |
| `.env` | Le jeton Apify. Modèle : `.env.example`. |
| `pipeline/etat.md` | Le carnet de bord, il nomme des personnes réelles. Modèle : `pipeline/etat.example.md`. |
| `pipeline/instantane-*.json` | Les instantanés de la base, pour le diff quotidien. |
| `pipeline/a-chercher.json`, `trouves.json`, `incertains.json` | Les entrées et sorties de la recherche LinkedIn en masse. |
| `pipeline/linkedin-introuvables.txt` | Les recherches déjà tentées sans succès, pour ne pas les relancer. |
| `pipeline/journal/` | Les logs des passages quotidiens. |

## La structure

```
CLAUDE.md                       Les règles du projet, lues à chaque session
config.example.md               Modèle de configuration, à copier en config.local.md
brain-map.example.md            Modèle de carte du second brain, facultatif
.env.example                    Modèle pour le jeton Apify

.claude/skills/
  setup-network/SKILL.md        L'installation. Demande la base Notion, la crée, écrit la config
  enrich-person/SKILL.md        Le skill de travail. Enrichissement, meetings, follow-up
  brain-sync/SKILL.md           Le pont vers le second brain, lecture et écriture

knowledge/
  never-eat-alone-concepts.md   La méthode réseau, en concepts actionnables
  disc-4-profils.md             Les 4 couleurs DISC
  disc-surrounded-by-idiots.md  La grille de lecture DISC
  art-of-seduction.md           Les 9 archétypes de séduction
  second-brain.md               Comment brancher et lire un second brain, facultatif
  skill-research-profiles-source.md   Un skill de recherche antérieur, gardé comme référence
  art-of-gathering.md           Designer une rencontre ou un dîner qui marque (Priya Parker)

pipeline/
  diff-instantane.py            Compare deux instantanés, sort les lignes à traiter
  apify-linkedin.py             Recherche LinkedIn en masse via Apify, facultatif
  run-quotidien.sh              Un passage complet sans surveillance
  launchd.plist.example         Le déclencheur quotidien sur macOS, à 19h
  etat.example.md               Modèle de carnet de bord
```

## Le principe de fond

Deux règles portent tout le reste.

**Si je ne trouve pas, je ne remplis pas.** Aucune invention, aucune déduction
présentée comme un fait. Une case vide se voit et se corrige, une valeur fausse
ne se voit jamais. Un profil LinkedIn homonyme est pire qu'une case vide.

**Le partage des colonnes est étanche.** L'agent remplit ce qui est factuel et
trouvable : `Company`, `Location`, `Expertise`, `Sector`, `LKD`, `Email`,
`Notes on the relationship`, `Couleur`, `Point commun humain`. Il ne touche
jamais aux colonnes de jugement, qui appartiennent au propriétaire :
`Relationship to them`, `How close we are`, `How important they are`, `Met in`,
`Last talk`, `Téléphone`.

Le score `How important they are` pilote la profondeur du travail. Un 5 reçoit
une fiche complète avec profil de communication et point commun humain sourcé,
un 1 reçoit une simple identification. Sans score, l'agent s'arrête et demande.

## L'usage courant

```
enrichis Ada Lovelace
prep-moi pour mon call avec Grace Hopper
j'ai rencontré <nom>, voilà le compte rendu : ...
fais le passage quotidien
```

## Notes

Les résumés de `knowledge/` sont des notes de lecture personnelles. Les livres
dont ils viennent appartiennent à leurs auteurs et à leurs éditeurs.
