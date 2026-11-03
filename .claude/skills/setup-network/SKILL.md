---
name: setup-network
description: Installe Sherlock the Networker sur la machine et le compte Notion de la personne qui vient d'ouvrir le dossier. Demande quelle base Notion sert de source unique, la retrouve ou la crée avec les bonnes colonnes, vérifie le schéma, et écrit config.local.md. Invoquer au tout premier lancement, quand config.local.md est absent, quand un identifiant Notion ne répond plus, ou quand le propriétaire veut changer de base.
---

# setup-network

Ce skill ne sert qu'à une chose : savoir **dans quelle base Notion on écrit**.
Tant qu'on ne le sait pas, on ne touche à rien. Écrire dans la mauvaise base est
la seule erreur du projet qu'on ne peut pas rattraper proprement.

## Quand l'invoquer

- `config.local.md` est absent du dossier. C'est le cas au premier lancement
  après un clone.
- Un identifiant de `config.local.md` renvoie une erreur Notion, la base a été
  supprimée ou déplacée.
- Le propriétaire dit qu'il veut changer de base, ou qu'il en a créé une autre.

## Étape 1 : se présenter, en trois lignes

Avant toute question, dire ce que fait l'outil et ce qu'on va lui demander.
Court, pas de tirade.

> Sherlock the Networker tient ton réseau professionnel dans une base Notion.
> Il enrichit chaque personne, il retrouve les LinkedIn, il prépare tes rendez-vous
> et il écrit tes follow-up. J'ai besoin de savoir quelle base Notion je dois
> utiliser, et comment je dois t'appeler.

## Étape 2 : les questions

Poser les questions groupées, pas une par message.

1. **Ton prénom**, celui qui apparaîtra dans les fiches et les notifications.
2. **La base Notion.** Trois cas de figure, laisser choisir :
   - *J'ai déjà une base de contacts* : demander de coller l'URL de la page ou
     de la base Notion.
   - *J'ai une page Notion mais pas de base* : demander l'URL de la page, on
     créera la base dedans.
   - *Je n'ai rien* : on crée la page et la base à la racine de l'espace de
     travail.
3. **La base de staging**, la file d'attente où les nouvelles personnes sont
   déposées avant d'entrer dans la base principale. Facultative. Demander si le
   propriétaire en veut une, et proposer de la créer si oui.
4. **Apify**, facultatif aussi. Ne poser la question que si le propriétaire
   parle de recherche LinkedIn en masse. Sinon, ne pas en parler à
   l'installation, ça encombre.

**Ne jamais deviner l'URL de la base.** S'il n'y en a pas de fournie, chercher
avec `notion-search` et **faire confirmer** le résultat avant de l'écrire dans
la configuration. Une base homonyme dans l'espace de travail, et on écrit chez
le voisin.

## Étape 3 : résoudre les identifiants

Depuis l'URL donnée :

1. `notion-fetch` sur l'URL. Elle rend la page, et si la page contient une base,
   l'identifiant `collection://` de la data source.
2. Noter aussi l'identifiant `view://` de la vue par défaut. Il sert aux scans
   quotidiens, parce que la lecture en mode `view` n'a **pas de quota**, alors
   que la lecture SQL en a un et qu'il se prend vite.
3. Si l'URL pointe une page sans base, passer à l'étape 4.

## Étape 4 : créer ou compléter la base

Le schéma attendu. Les noms de colonnes sont en anglais, ils ne se traduisent
pas, les skills les cherchent tels quels.

| Colonne | Type | Qui la remplit |
|---|---|---|
| `Name` | titre | les deux |
| `Email` | email | Claude, **c'est la clé d'identité** |
| `Company` | texte | Claude |
| `Location` | select | Claude |
| `Expertise` | multi-select | Claude |
| `Sector` | select ou multi-select | Claude |
| `LKD` | url | Claude |
| `Notes on the relationship` | texte | Claude |
| `Couleur` | select : 🔴 rouge, 🟡 jaune, 🟢 vert, 🔵 bleu | Claude, toujours une inférence |
| `Point commun humain` | texte | Claude |
| `Relationship to them` | texte | **le propriétaire seul** |
| `How close we are` | nombre 1 à 5 | **le propriétaire seul** |
| `How important they are` | nombre 1 à 5 | **le propriétaire seul** |
| `Met in` | texte ou date | **le propriétaire seul** |
| `Last talk` | date | **le propriétaire seul** |
| `Téléphone` | téléphone | **le propriétaire seul** |

L'icône de chaque ligne est le **drapeau de la nationalité** de la personne.

Deux cas :

- **La base existe déjà.** Comparer ses colonnes au tableau. Lister à l'écran ce
  qui manque, puis **demander l'autorisation avant d'ajouter quoi que ce soit**.
  Ne jamais renommer ni supprimer une colonne existante, même si elle ressemble
  à une colonne du tableau. S'il y a un doute, par exemple une colonne
  `LinkedIn` là où le projet attend `LKD`, demander laquelle utiliser et écrire
  la réponse dans `config.local.md`.
- **La base n'existe pas.** La créer avec `notion-create-database`, toutes les
  colonnes du tableau, dans la page indiquée. Puis proposer la base de staging
  si elle a été demandée, avec ses cinq colonnes : `Nom`, `E-mail`, `URL`,
  `How close we are`, `How important they are`.

## Étape 5 : écrire config.local.md

Partir de `config.example.md` et remplir. Écrire les vraies valeurs, pas des
approximations. Si la base de staging n'a pas été voulue, laisser sa section
vide en le disant explicitement, par exemple `Pas de base de staging`.

Vérifier ensuite que `config.local.md` est bien couvert par `.gitignore`. Il
contient les identifiants Notion du propriétaire, il ne part jamais sur GitHub.

Si Apify a été demandé, copier `.env.example` en `.env`, y mettre le jeton, et
vérifier que `.env` est bien ignoré lui aussi.

## Étape 6 : le carnet de bord

Créer `pipeline/etat.md` à partir de `pipeline/etat.example.md`, avec la date du
jour et une ligne qui dit d'où on part, par exemple le nombre de lignes déjà
présentes dans la base.

## Étape 7 : confirmer, et s'arrêter là

Afficher un récapitulatif court :

```
Installation terminée

Base principale : <nom> (<nombre> lignes)
Base de staging : <nom>, ou "aucune"
Colonnes ajoutées : <liste, ou "aucune, la base était déjà au bon format">
Configuration écrite dans config.local.md, ignorée par git.

Tu peux maintenant me dire "enrichis <un nom>", ou me laisser faire un premier
passage sur les lignes incomplètes.
```

**Ne pas enchaîner sur un enrichissement de sa propre initiative.** Le premier
passage touche une vraie base de vraies personnes, il se demande.

## Les passages automatiques, facultatifs

N'en parler que si le propriétaire demande un passage sans surveillance.

Trois scripts existent, et chacun a son modèle `launchd` à côté :

| Script | Modèle launchd | Quand |
|---|---|---|
| `pipeline/run-quotidien.sh` | `pipeline/launchd.plist.example` | tous les jours à 19h00 |
| `pipeline/run-meetings.sh` | `pipeline/launchd-meetings.plist.example` | tous les jours à 20h00 |
| `pipeline/run-relances.sh` | `pipeline/launchd-relances.plist.example` | le dimanche à 7h45 |

Les scripts déduisent le dossier de leur propre emplacement, il n'y a rien à y
modifier. Les modèles `launchd`, eux, portent un chemin absolu à adapter. Ils
s'installent en les copiant dans `~/Library/LaunchAgents/` sous leur nom
définitif, c'est-à-dire sans le suffixe `.example`, puis avec `launchctl load`.

**Ne rien installer sans demande explicite, et le dire clairement** : ce sont
des écritures dans Notion faites sans personne devant l'écran.
