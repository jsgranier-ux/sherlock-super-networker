# Le second brain

Sherlock n'a de valeur que s'il sait à qui il parle et pour qui il travaille. Une
base Notion dit qui est dans le réseau. Elle ne dit pas qui est le propriétaire, ce
qu'il cherche cette année, ni ce qu'il a déjà vécu avec ces gens. C'est le rôle du
second brain.

Le second brain est **facultatif**. S'il n'est pas configuré, Sherlock fonctionne
sans, il travaille juste à l'aveugle sur le contexte personnel. S'il est configuré,
il devient obligatoire de le lire.

## Est-il branché

Regarder la section **Second brain** de `config.local.md`.

- **Section absente ou vide** : pas de second brain. Ne pas en chercher un, ne pas
  en proposer un à chaque message. Le mentionner une fois, si le propriétaire pose
  une question à laquelle un second brain aurait répondu.
- **Section remplie** : elle donne le chemin du vault et le chemin de la carte
  locale. Le vault est accessible par le lien symbolique `brain/` à la racine du
  dossier.

Vérifier que le lien répond avant de s'en servir :

```bash
ls brain/ >/dev/null 2>&1 || echo "le lien brain/ est cassé"
```

S'il est cassé, le refaire avec le chemin de `config.local.md` :

```bash
ln -sfn <chemin absolu du vault> brain
```

Le lien est dans `.gitignore`. Il ne part jamais sur GitHub.

## La forme attendue

Sherlock sait lire un vault de type **brain-starter** : un dossier Obsidian avec
`_system/` pour les règles et `wiki/` pour le contenu, découpé en cinq types de pages
qui vivent chacun dans son dossier.

```
brain/
  _system/
    domains.md        qui est le propriétaire, ses missions, comment le traiter
    schema.md         le schéma des 5 types de pages
    retrieval.md      le protocole de lecture
  wiki/
    people/           les fiches person-*
    sources/          les transcripts, voice memos, articles ingérés
    concepts/         les idées distillées
    syntheses/        les écrits multi-sources, dont les livres et les portraits
    projects/         les projets actifs
```

Si le vault du propriétaire a une autre forme, ne pas la deviner. Lire son
`_system/` s'il en a un, sinon demander comment il est rangé et l'écrire dans la
carte locale.

## La carte locale

`brain-map.local.md`, à la racine du dossier, est la carte de **ce** second brain :
les pages qui portent l'identité du propriétaire, ses hubs de routage, et la
correspondance de ses champs avec les colonnes de sa base Notion. Il est gitignoré,
comme `config.local.md`, parce qu'il parle d'une vraie personne.

Le modèle vierge est `brain-map.example.md`.

**Lire la carte au début de toute session qui touche une personne.** Elle est courte,
et elle évite de partir chercher au hasard dans plusieurs centaines de fichiers.

## Comment on lit : grep d'abord, feuilles ensuite

C'est le protocole du vault lui-même (`brain/_system/retrieval.md`), repris sans
changement.

1. **Grep les mots-clés dans `brain/wiki/`.** Le wiki est l'index, pas la carte. Un
   sujet neuf, absent de toute table de routage, se trouve quand même par grep.

   ```bash
   grep -ril "<mot-clé>" brain/wiki/
   ```

2. **Descendre aux feuilles détaillées** : la fiche complète, la source, le
   transcript. Ne jamais répondre depuis le résumé d'un hub, depuis le contexte
   auto-chargé, ni depuis un souvenir de session.

3. **Répondre cité**, en nommant la page d'où vient l'information.

Pour une question profonde ou qui traverse plusieurs pages, dispatcher un agent
Explore sur `brain/wiki/` plutôt que de gratter fichier par fichier.

**Une mémoire est un pointeur, jamais une donnée.** Se souvenir qu'une personne
travaille quelque part n'autorise pas à l'écrire. On rouvre la fiche.

## Ce que le brain change concrètement

**Avant d'enrichir quelqu'un.** Chercher sa fiche `person-*`. Si elle existe, tout ce
qu'elle contient est acquis : on ne relance pas une recherche déjà faite, on complète
le trou. Vérifier aussi les sources qui la citent, un transcript de call vaut mieux
que dix recherches web.

**Avant de préparer un rendez-vous.** La fiche dit comment aborder la personne, ce
qu'il ne faut pas dire, ce que le propriétaire peut lui offrir, et par qui passer
pour une intro chaude. Le brain sait souvent que le contact n'est pas froid.

**Avant de juger si une personne compte.** Un contact ne se juge pas dans l'abstrait,
il se juge contre les missions en cours du propriétaire, listées dans
`brain/_system/domains.md`. Une personne utile à une mission ne vaut pas la même
chose qu'une personne utile à une autre. Le dire dans les notes plutôt que de poser
une importance générique.

**Avant d'écrire un message en son nom.** `brain/_system/domains.md` porte la section
"How to treat me" et la voix du propriétaire. On s'y conforme.

**Après un compte rendu de meeting.** Le meeting est une information nouvelle sur une
personne réelle. Il va dans Notion, et il va aussi dans le brain. Voir le skill
`brain-sync`.

## Qui est la source de vérité sur quoi

| Sujet | Source de vérité |
|---|---|
| Les faits du réseau : boîte, ville, LinkedIn, email, expertise, secteur | **Notion** |
| Les jugements du propriétaire : proximité, importance, où il l'a rencontré | **Notion**, et lui seul les écrit |
| Le contexte long : histoire de la relation, comment aborder, quoi offrir | **le brain** |
| Ce qui s'est dit dans un call | **le brain**, dans une page `source-*` |
| Qui est le propriétaire, ses missions, sa voix | **le brain**, `_system/domains.md` |

Quand les deux se contredisent sur un fait, Notion gagne et on corrige le brain.
Quand ils se contredisent sur du contexte, on demande, on ne tranche pas seul.

## Comment on écrit dans le brain

Sherlock écrit directement dans `brain/wiki/`. Les règles du vault s'appliquent
intégralement. Le détail de la procédure est dans le skill `brain-sync`, et le schéma
qui fait foi est `brain/_system/schema.md`, à relire avant d'écrire un type de page
qu'on n'a pas déjà écrit dans la session.

Les dix règles à ne jamais enfreindre :

1. **Le bon dossier.** Une fiche personne va dans `brain/wiki/people/`, jamais
   ailleurs. Un compte rendu de call va dans `brain/wiki/sources/`.
2. **Le slug est le nom du fichier.** `[a-z0-9-]+`, minuscules, tirets, sans accent.
   `person-ada-lovelace`, jamais `person-Ada-Lovelace` ni `person_ada`.
3. **Les wikilinks sont de la forme `[[type-slug]]`.** Jamais `[[Ada Lovelace]]`,
   jamais `[[person:ada-lovelace]]`.
4. **Tout lien du frontmatter apparaît aussi dans le corps.** Obsidian n'affiche pas
   dans son graphe les liens qui ne vivent que dans le YAML. Une section
   `## Connexions` en bas de page suffit.
5. **`publish: false` par défaut.** On ne le passe jamais à `true` de sa propre
   initiative.
6. **`evidenced-by:` appartient au propriétaire.** On le propose, on ne le remplit
   pas.
7. **Altitude.** Une fiche `person-*` est une feuille, elle porte le détail, aussi
   long qu'il le faut. Le hub réseau est une carte, il route et reste mince. On ne
   recopie jamais une fiche dans le hub, on met un lien annoté d'une ligne.
8. **Zéro duplication.** Une information vit dans une seule page. Partout ailleurs,
   c'est un lien.
9. **Les backlinks.** Quand on écrit `references: [[X]]` sur une page, la page X
   reçoit `mentioned-in:` vers cette page. À faire dans la foulée.
10. **Toute nouvelle fiche personne entre dans le hub réseau.** Une fiche que le hub
    ne pointe pas est une fiche morte.

## Ce qu'on n'écrit jamais dans le brain

- Une déduction non sourcée. La règle "si je ne trouve pas, je ne remplis pas" vaut
  ici comme dans Notion.
- Quoi que ce soit dans `brain/_system/`. Ces fichiers sont co-détenus. Claude
  propose, le propriétaire valide.
- Les jugements du propriétaire sur ses contacts. Ils vivent dans Notion.
- Une fiche pour quelqu'un dont on n'a qu'un nom. Un stub vide pollue le graphe.

## La voix

Celle du brain et celle de Sherlock sont la même. Zéro em-dash, zéro en-dash, phrases
complètes, pas de tournures à odeur d'IA, pas de ton inspirationnel. Direct et
honnête, sans flatterie. Si le vault porte des règles de voix plus précises dans
`_system/`, elles priment.
