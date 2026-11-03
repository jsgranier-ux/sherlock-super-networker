---
name: brain-sync
description: Lit le second brain du propriétaire avant tout travail sur une personne, et y répercute ce que Sherlock apprend. Retrouve la fiche person-* existante, en crée une quand elle manque, verse un compte rendu de meeting en page source-*, met à jour le hub réseau et les backlinks. Invoquer avant d'enrichir quelqu'un, avant de préparer un rendez-vous, après un compte rendu de meeting, ou quand le propriétaire demande ce que le brain sait de quelqu'un.
---

# brain-sync

Le pont entre Sherlock et le second brain. Il fait deux choses, et il fait toujours
la première avant la seconde : **il lit**, puis **il écrit**.

Le mécanisme général est dans `knowledge/second-brain.md`. La carte de ce vault est
dans `brain-map.local.md`. Le schéma qui fait foi est `brain/_system/schema.md`.

## Préalable, à chaque invocation

1. Lire la section **Second brain** de `config.local.md`. Absente ou vide, il n'y a
   pas de second brain : le dire en une ligne et s'arrêter là. Sherlock travaille
   sans, ce n'est pas une erreur.
2. Vérifier que le lien répond : `ls brain/ >/dev/null 2>&1`. Cassé, le refaire avec
   le chemin de `config.local.md`, ou le signaler si le chemin lui-même est mort.
3. Lire `brain-map.local.md`. Court, et il évite de chercher au hasard dans plusieurs
   centaines de fichiers.

## Partie 1, lire

### Retrouver une personne

L'ordre, du plus fiable au moins fiable. S'arrêter dès qu'on a une correspondance
sûre.

```bash
ls brain/wiki/people/ | grep -i "<nom>"
grep -ril "<prénom nom>" brain/wiki/
grep -ril "<url linkedin sans le protocole>" brain/wiki/
grep -ril "<email>" brain/wiki/
```

Le nom de fichier suit `person-prenom-nom`, sans accent. Chercher "Gregoire" et
"Grégoire", "Herve" et "Hervé". Chercher aussi le prénom seul : le vault contient des
orthographes approximatives, exactement comme Notion.

Une recherche exacte qui ne trouve rien ne prouve rien. Élargir avant de conclure à
une absence.

### Lire ce qu'on a trouvé

La fiche `person-*` d'abord, en entier. Puis, **obligatoirement**, les sources qu'elle
cite. Un transcript de call vaut mieux que dix recherches web, et il est déjà là.

```bash
grep -o "\[\[source-[a-z0-9-]*\]\]" brain/wiki/people/person-<slug>.md | sort -u
```

Descendre dans chacune. Ne jamais répondre depuis le seul résumé de la fiche.

### Ce qu'on en tire

- **Ce qui est déjà su.** On ne relance pas une recherche déjà faite. Si la fiche
  donne le LinkedIn, la boîte et le parcours, le travail restant est le trou, pas le
  tout.
- **Ce qui rend le contact chaud.** Le brain sait souvent qu'une intro existe, qu'un
  ami commun est déjà dans le réseau, ou que la personne a déjà parlé du propriétaire
  publiquement. C'est l'information la plus chère du vault.
- **Ce qu'il ne faut pas dire.** Les fiches abouties portent une section de red flags.
  La lire avant d'écrire le moindre message.
- **Contre quelle mission cette personne compte.** Les missions sont dans
  `brain-map.local.md` et dans `brain/_system/domains.md`. Une personne qui ne sert
  aucune mission, c'est une information utile, et on le dit.

### Si la personne n'est pas dans le brain

C'est un cas normal. Le vault et la base Notion ont divergé. On le note, on fait le
travail avec ce qu'on a, et on crée la fiche à la partie 2 si la personne le mérite.

## Partie 2, écrire

### Quand on écrit, et quand on n'écrit pas

On écrit dans le brain quand il y a **une information nouvelle et sourcée** sur une
personne réelle :

- un compte rendu de meeting, un call, une rencontre ;
- une recherche approfondie qui a produit du contexte, pas juste une URL LinkedIn ;
- un fait qui contredit ce que la fiche affirme.

On n'écrit pas :

- pour un simple LinkedIn retrouvé. Ça va dans Notion, ça n'a rien à faire dans le
  vault ;
- pour quelqu'un dont on n'a qu'un nom. Un stub vide pollue le graphe ;
- pour une déduction non sourcée. La règle "si je ne trouve pas, je ne remplis pas"
  vaut ici aussi ;
- jamais dans `brain/_system/`. Ces fichiers sont co-détenus, on propose, le
  propriétaire valide.

### Créer une fiche personne

Fichier : `brain/wiki/people/person-<prenom>-<nom>.md`. Slug en `[a-z0-9-]+`,
minuscules, tirets, sans accent. Le nom du fichier et le champ `slug` sont
identiques.

```yaml
---
type: person
slug: person-prenom-nom
title: Prénom Nom
created: AAAA-MM-JJ
role: <poste et contexte, une à trois lignes>
company: <boîte>
sector: <secteur>
expertise: <expertise>
linkedin: https://www.linkedin.com/in/<slug>/
city: <ville>
met-in: <comment le propriétaire l'a rencontré, vocabulaire existant du vault>
network-status: Pas commencé
seduction-profile: <couleur DISC en minuscules, si établie>
references:
  - "[[source-slug]]"
  - "[[person-slug]]"
mentioned-in:
  - "[[pro-network]]"
publish: false
---
```

Ne remplir que les champs qu'on peut sourcer. Un champ absent vaut mieux qu'un champ
faux. Le vocabulaire de `met-in` en usage est listé dans `brain-map.local.md`, s'y
tenir plutôt que d'inventer une valeur de plus.

Structure du corps, calquée sur la fiche la plus complète du vault et allégée
selon ce qu'on sait :

```markdown
LinkedIn : <url>
<autres liens publics, un par ligne>

---

## Interactions récentes

- **AAAA-MM-JJ, <ce que c'était>.** <ce qui s'est dit, deux à cinq lignes>. Détail
  complet : [[source-slug]].
- **Engagements** : <qui fait quoi, avec les délais>.

## 1. Snapshot

<un paragraphe : qui est cette personne, et pourquoi elle compte pour le
propriétaire>

## 2. La boîte

<ce qui est vérifié sur son entreprise, avec les chiffres et les URL>

## 3. Parcours

<ce qui est vérifié, chronologique>

## 4. Personnalité et style

<observable, sourcé : ses écrits, sa façon de parler>

## 5. Le côté humain

<le point commun réel avec le propriétaire, sourcé. Introuvable, on l'écrit et on
interdit le bluff>

## 6. Comment l'aborder

- **🎨 Couleur (DISC)** : <couleur> [inférence]. Pourquoi, et ce que ça implique.
- **🎭 Archétype de séduction** : <archétype>, si la fiche le mérite.
- **⏱️ Ouvertures** : <ce qu'on peut lâcher dans les 5 premières minutes>
- **🎁 Le service à rendre en premier** : <concret, et dans sa monnaie à elle>
- **🌉 L'ask et le pont** : <ce que le propriétaire veut, dans l'ordre>
- **🚫 Red flags** : <ce qu'il ne faut surtout pas faire>
- **Canal** : <intro chaude par qui, ou froid par où>

## Sources

| Source | URL | Pertinence |
|---|---|---|

**Confidence level** : <haute, moyenne, basse>. <combien de sources distinctes>

**Limites honnêtes** : <ce qui n'a pas pu être établi>

## Connexions

- [[source-slug]] : <ce que la source apporte>
- [[person-slug]] : <le lien entre les deux>
```

Marquer `✅` ce qui est vérifié par deux sources, `[inférence]` ce qui est déduit, et
`⚠️` ce qui appelle une précaution. C'est la convention du vault, elle se lit d'un
coup d'œil.

### Verser un compte rendu de meeting

Un meeting devient **une page `source-*`**, pas un paragraphe de plus dans la fiche.
C'est la règle d'altitude du vault : la feuille porte le détail, et la fiche personne
pointe vers elle.

Fichier : `brain/wiki/sources/source-<sujet>-<AAAA-MM-JJ>.md`.

```yaml
---
type: source
slug: source-<sujet>-AAAA-MM-JJ
source-type: transcript
title: <titre lisible>
created: AAAA-MM-JJ
references:
  - "[[person-slug]]"
  - "[[project-slug]]"
publish: false
---
```

Corps : `## TL;DR`, `## Key claims`, `## Quotes`, `## Open questions`, puis
`## Transcript` si on a le texte intégral. Le schéma complet est dans
`brain/_system/schema.md`.

Ensuite, et seulement ensuite, ajouter dans la fiche personne une puce sous
`## Interactions récentes`, datée, de deux à cinq lignes, qui renvoie à la source. Le
plus récent en haut. **Ne pas recopier le compte rendu dans la fiche**, ce serait une
duplication.

### Mettre à jour le hub réseau

Toute fiche nouvelle ou substantiellement modifiée se répercute dans le hub réseau
(`brain/wiki/syntheses/pro-network.md`, chemin confirmé par `brain-map.local.md`).

1. Ajouter `"[[person-slug]]"` dans `references:` du hub, si absent.
2. Ajouter dans le corps une ligne annotée d'une phrase : qui c'est, et pourquoi on
   irait la voir. Un lien nu oblige à tout ouvrir, c'est de la friction.
3. Si le hub porte une ligne d'état datée en haut, la re-dater.

Une fiche que le hub ne pointe pas est une fiche morte.

### Les backlinks

Chaque `references: [[X]]` écrit appelle un `mentioned-in:` en retour sur la page X.
Le faire à la main dans la foulée, c'est deux lignes.

Après une session où plusieurs fiches ont été écrites, lancer le skill
`recompute-backlinks` **depuis le dossier du brain**, pas depuis Sherlock. Il propose
un diff dans `brain/_outputs/` avant d'appliquer, c'est le garde-fou du vault.

### Corriger le brain quand Notion le contredit

Sur un fait du réseau, Notion gagne : boîte, ville, LinkedIn, email, expertise,
secteur. Corriger le champ dans la fiche, et le dire dans la sortie en chat.

Sur du contexte, on ne tranche pas seul. On le signale au propriétaire.

## Après avoir écrit

Vérifier trois choses, elles cassent le vault silencieusement :

```bash
# 1. Le nom de fichier et le slug correspondent
grep -H "^slug:" brain/wiki/people/person-<slug>.md

# 2. Les wikilinks écrits pointent vers des pages qui existent
for l in $(grep -o "\[\[[a-z0-9-]*\]\]" brain/wiki/people/person-<slug>.md | tr -d '[]' | sort -u); do
  find brain/wiki -name "$l.md" | grep -q . || echo "lien mort : $l"
done

# 3. publish est bien à false
grep -H "^publish:" brain/wiki/people/person-<slug>.md
```

Un lien mort n'est pas toujours une erreur, le vault en tolère vers des pages à
créer. Le signaler, ne pas le supprimer d'office.

## Sortie en chat

Courte, jamais une copie de ce qu'on a écrit.

```
Brain, <Nom>

Trouvé dans le brain : <ce que le vault savait déjà, ou "rien, fiche absente">
Ce qui change le travail : <l'intro chaude, le red flag, le point commun, ou "rien">
Écrit : <fiche créée / interactions mise à jour / source-<slug> créée / hub mis à jour>
À valider par toi : <ce que je n'ai pas tranché>
```

## Règles dures

1. **Lire avant d'écrire.** Toujours. Une fiche écrite sans avoir lu l'existante crée
   un doublon ou écrase du travail.
2. **Le schéma du vault prime** sur tout ce que dit ce skill. En cas de doute, relire
   `brain/_system/schema.md`.
3. **Ne jamais inventer.** "Non trouvé" quand l'info est absente.
4. **Deux sources minimum** pour un fait posé comme vérifié. En dessous, `[à
   confirmer]`.
5. **`publish: false`**, toujours, sans exception de sa propre initiative.
6. **Jamais dans `brain/_system/`.**
7. **Jamais les jugements du propriétaire.** `How close we are` et `How important they
   are` vivent dans Notion.
8. **Zéro em-dash, zéro en-dash**, dans le vault comme partout ailleurs.
