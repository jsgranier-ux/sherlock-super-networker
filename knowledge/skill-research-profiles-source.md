---
name: research-profiles
description: Deep profile research for founders / operators le propriétaire wants to approach (SF founders, advisors potentiels, investisseurs cibles, anyone he meets and needs to understand). Browse activement plusieurs sources (LinkedIn, X / Twitter, company website, Crunchbase / Dealroom, podcasts, YouTube, blogs / Substack, Instagram), recherche riche mais SYNTHÉTISÉE (pas un pavé), produit une fiche `person-*` claire : recherche dense (podcast / vidéo / article / LinkedIn / boîte) + UNE section "comment l'aborder" (couleur DISC + type de séducteur/archétype Art of Seduction + leviers de séduction + ouvertures/hooks + service à rendre + pont vers l'ask + sortie/follow-up). Output va dans `wiki/people/` après validation user. Output-before-write strict. Multiple passes obligatoires (pas se limiter au premier lien). Invoke phrases : "research X", "fais-moi la fiche de X", "research profile de X", "prep meeting avec X", "comment j'approche X", "brief sur X". le propriétaire drop le nom + LinkedIn URL si possible + 1 ligne de contexte.
---

# research-profiles

Skill personnalisé le propriétaire pour préparer ses rencontres founders / operators / investisseurs / advisors potentiels. Donne au propriétaire un dossier suffisamment dense pour comprendre la personne, identifier les angles d'approche, et hooker la conversation dès le premier contact.

## When to invoke

Le user dit l'une des phrases suivantes (ou équivalents) :
- "Research X"
- "Fais-moi la fiche de X"
- "Research profile de X"
- "Je rencontre X, prep-moi"
- "Brief sur X avant meeting"
- "Comment j'approche X"
- Drop un LinkedIn URL + nom + 1 ligne de contexte

## Inputs

**Required** :
- Nom complet (prénom + nom)
- 1 ligne de contexte : rôle / boîte / pourquoi le propriétaire s'intéresse

**Recommandé mais optionnel** :
- LinkedIn URL (accélère drastiquement la recherche)
- Company website URL
- Article URL spécifique si le propriétaire en a un
- Tout brief pré-écrit que le propriétaire a déjà sur la personne

## Pre-flight checks (HALT-don't-bootstrap)

1. **`_system/domains.md` customisé** (pas le stub initial). Sinon : pointer le propriétaire vers STARTER-PROMPT.
2. **`_system/CLAUDE.md` lu** : appliquer les guidelines (anti-confirmation bias, devil's advocate, thèse business).
3. **`wiki/people/` existe**.
4. **Vérifier doublon** : si une fiche `person-<firstname-lastname>.md` existe déjà → enrichir au lieu de dupliquer.

Si une vérification échoue, surface le gap et stop.

## Algorithm (les 8 étapes)

### Étape 1 - Cross-reference le brain existant

Avant tout browsing externe, cherche dans le brain :
- Existe-t-il une page `person-<slug>` ?
- La personne est-elle mentionnée dans des sources (notes de meetings, etc.) ?
- Est-elle citée dans un concept / synthesis ?
- Est-ce qu'un advisor du propriétaire la connaît ?

→ Si oui, **enrichir au lieu de partir from scratch**. Cite ce que le brain sait déjà.

### Étape 2 - Browsing multi-source (multiple passes, pas juste 1 lien)

Browse dans cet ordre, **minimum 1 search + 1 fetch par source** (et plus si possible) :

**Pass 1 - LinkedIn (parcours + posts récents)**
- WebSearch "`<name>` linkedin" + variations
- WebFetch profile URL si possible
- Cherche posts récents (3 derniers mois), reposts, commentaires
- Note : le ton, ce qu'il/elle considère important

**Pass 2 - Company (stage + funding + team)**
- WebSearch "`<company>` funding" / "`<company>` Crunchbase"
- WebSearch "`<company>` Dealroom" / "`<company>` TechCrunch"
- Stage exact (pre-seed / seed / Series A...), dernier montant levé, investisseurs clés
- Team size, traction publique si disponible

**Pass 3 - X / Twitter (thèses + hot takes + style)**
- WebSearch "`<name>` twitter" ou handle si connu
- WebFetch des threads spécifiques si URLs accessibles
- Identifier : thèses récurrentes, hot takes, sur quoi il/elle réagit fort, style d'écriture (long-form ? snipes ? technical ?)

**Pass 4 - Podcasts + YouTube (interviews + ideas fortes)**
- WebSearch "`<name>` podcast" / "`<name>` interview"
- Au moins 2 podcasts identifiés si disponibles
- WebFetch les notes / transcripts (Lenny's, Pivot, 20VC, All-In, founder-specific)
- Extraire : sa thèse claire, ses convictions, ce qui le/la fait vibrer

**Pass 5 - Blog / Substack / essays personnels**
- WebSearch "`<name>` blog" / "`<name>` substack"
- WebFetch les essays les plus partagés / les plus récents
- Sa pensée explicite, ses obsessions

**Pass 6 - LE CÔTÉ HUMAIN (pass obligatoire, jamais sacrifiée)**

C'est la pass qui fait la différence entre une fiche et un dossier utile. **Chercher qui est la personne, pas ce qu'elle fait** : ses passions, ses défis, ses réussites personnelles, d'où elle vient.

- WebSearch "`<name>` instagram" (si public), "`<name>` interview personal", "`<name>` about me"
- **Side interests** : sport, lectures, voyages, cuisine, musique, famille, causes
- **Formation** : fac, école, MBA, échanges. Le réseau d'anciens est une source sous-exploitée et un point commun instantané
- **D'où elle vient** : ville d'origine, expat, immigration, parcours non linéaire
- **Ses galères racontées** : les refus, les échecs, les périodes fauchées. C'est ce que les gens racontent eux-mêmes et sur quoi personne ne les relance
- **Sources faciles à ne pas snober** : Google tout court, le site de la boîte (page "about", "team", "our story"), les articles de presse locale, les rapports annuels, les pages alumni
- Le ton perso vs le ton pro : souvent deux personnes différentes

**Pass 7 - Cross-référencement avec le réseau du propriétaire**
- Est-ce qu'un des connecteurs connus du réseau connaît cette personne ?
- Possibilité d'intro chaude vs cold approach ?
- Si oui, mentionner explicitement comme angle d'approche.

**Règle d'exhaustivité (renforcée)** : viser **5+ sources solides**, et **plusieurs fetch par source** (ne JAMAIS s'arrêter au premier lien). Creuser : posts récents, threads spécifiques, 2+ podcasts, essays, mentions par d'autres. Le but = un dossier *hyper exhaustif*, tout ce qu'il serait intéressant pour le propriétaire de savoir avant de la croiser. Minimum absolu = **3 sources distinctes** ; en dessous → flag explicite "confidence : faible" + demander des pointers au propriétaire.

**Doctrine du point commun humain (non négociable, ajoutée 2026-08-22 par le propriétaire).**

- Avant de rencontrer quelqu'un d'important, chercher **qui il est** : ses passions, ses défis, ses réussites. **Pas juste son job.**
- Chercher un **vrai point commun humain** (études, sport, ville, passions, parcours), pas juste un point commun business. Le business ouvre une conversation ; l'humain ouvre une relation.
- **Les gens sont flattés qu'on se soit renseigné sur eux.** Ça change immédiatement la qualité de l'échange. C'est le levier le moins cher et le plus sous-utilisé.
- Même les gens qui paraissent **naturellement** brillants en social préparent énormément en amont. Churchill préparait ses réparties. **L'aisance vient de la préparation, pas de l'improvisation.** Une fiche n'est pas de la triche, c'est ce que font les bons.
- Si le côté perso est **introuvable** (profil pro-only), le dire explicitement dans la fiche et **interdire le bluff** : chez un Rouge surtout, un compliment approximatif se repère en une seconde.


### Étape 3 - Cross-référencement + distinction faits / inférences

Pour chaque info :
- ✅ **Vérifié** = 2+ sources indépendantes le confirment
- [**inférence**] = 1 source ou déduit du ton / contexte
- "non trouvé" si rien

**Ne JAMAIS inventer**. Préférer "non trouvé" à du blabla générique.

### Étape 4 - Drafter la fiche `person-*` dans `_outputs/`

Save à `_outputs/person-<firstname-lastname>.md` (NOT directement dans `wiki/people/`).

**Structure obligatoire** (frontmatter + 6 sections + sources) — fiche **SYNTHÉTISÉE et claire**, recherche riche mais condensée, jamais un pavé de 17 pages :

```yaml
---
type: person
slug: person-<firstname-lastname>
title: Firstname Lastname
created: YYYY-MM-DD
role: <one-line role + boîte>
linkedin: <URL LinkedIn complète>      # OBLIGATOIRE dès qu'elle existe
tags: [sf-target, ai-native-founder]   # ajuste selon contexte
seduction-profile: <rouge|jaune|vert|bleu>   # [inférence] à confirmer
references: []
publish: false
---

## 1. Snapshot (3 lignes max)

Qui c'est, ce qu'il/elle fait, pourquoi ça compte. Une phrase percutante.

## 2. La boîte

- **Nom + one-liner** : (le vrai problème résolu, pas le marketing)
- **Stage** : pre-seed / seed / Series A / ...
- **Dernier raise** : montant + investisseurs clés
- **Team size + traction** : si publique
- **Why now** : pourquoi cette boîte existe maintenant

## 3. Sa thèse sur l'IA

- Conviction centrale (2-3 points concrets, pas vague)
- Ce sur quoi il/elle est contrarian ou tranché
- **Citations directes** si disponibles (interviews, posts, threads)

## 4. Parcours & track record

- Étapes clés (ce qu'il/elle a vraiment construit, pas juste les titres)
- Exits, échecs, pivots notables
- Forces démontrées vs zones de doute

## 5. Personnalité & style

- Type de personnalité [inférence appuyée sur signaux concrets : ton des posts, façon de parler en interview, choix de mots]
- Valeurs apparentes, ce qui l'anime, ce qui l'agace
- Style de communication (direct / visionnaire / technique / contrarian / quiet builder...)

## 6. Le côté humain (l'accroche au-delà du business) : SECTION OBLIGATOIRE

2 à 4 points, concrets et sourcés. Ce qu'on cherche :

- **Le vrai point commun avec le propriétaire** : sport, études, ville, parcours d'expat, une galère vécue en commun, une définition du succès partagée. Nommé explicitement, pas suggéré.
- **Ses passions et ce qui l'anime hors travail** (sport, famille, causes, création).
- **Ses défis et ses galères racontées par elle-même** : c'est là que les gens sont le plus vrais, et personne ne les relance dessus.
- **La phrase d'accroche perso** à sortir dans les 5 premières minutes, distincte du hook business.
- Si rien n'est trouvable : écrire ⚠️ **"profil pro-only en public, ne pas bluffer sur du perso"** et lister ce qui existe quand même (une story fondatrice, une formation, une anecdote qu'elle répète).

## 7. Comment l'aborder (la section actionnable — synthétisée, pas un pavé)

Tout ce qui sert à l'aborder, en une seule section claire. Pas de redite avec les sections recherche.

- **🎨 Couleur (DISC, [[synthesis-surrounded-by-idiots-2026-06-15]])** : <couleur dominante (+ secondaire)> [inférence à confirmer]. **Pourquoi** : les signaux de la section 5. **Ce que ça veut dire pour l'aborder** : le mode de com adapté à son moteur.
- **🎭 Type de séducteur (Art of Seduction, [[synthesis-art-of-seduction-2026-06-15]])** : quel des 9 archétypes la personne incarne (Charismatique / Star / Natural / Charmeur / Coquette / Rake / Ideal Lover / Dandy) → ce que ça dit sur comment résonner avec elle. **La couleur = comment elle communique ; l'archétype = comment elle séduit/charme.** Les deux ensemble → l'approche.
- **💘 Levier de séduction (calibré couleur + archétype, [[synthesis-art-of-seduction-2026-06-15]])** : le levier signature à déployer (garde-fou : respect + sincère).
  - 🔴 Rouge → droit au but, conviction, preuves ; [[concept-vulnerabilite-strategique]] (force puis faille). Le challenger, pas le courtiser.
  - 🟡 Jaune → énergie, le faire briller, fun ; [[concept-preuve-sociale-desirabilite]] (vie pleine, jamais déclarée). Gérer le suivi à sa place.
  - 🟢 Vert → tempo lent, rassurer, lien d'abord ; [[concept-retrait-strategique]] doux, confiance par la constance.
  - 🔵 Bleu → faits, zéro hype, précision ; [[concept-creer-le-manque]] via une question précise. Laisser le raisonnement.
- **⏱️ Ouvertures / hooks** : 2-3 références récentes précises (post / podcast / thread + date) à lâcher dans les first 5 min pour montrer qu'il a fait ses devoirs.
- **🎁 Quel service je peux lui rendre** (mode donneur) : ce que le propriétaire apporte d'abord (une intro, un insight, un test produit Kalent...).
- **🌉 Mon ask + le pont** : ce que le propriétaire veut de cette personne (ancré sur ses missions `domains.md` : Kalent / SF / content), et comment amener la conversation là sans forcer (l'ask en "demande d'avis", pas frontal, l'intro vient d'elle).
- **🚫 Red flags à éviter** : ce qui la rebute. Jamais se poser en job-seeker.
- **👋 Sortie / follow-up** : comment clôturer + le next step concret.
- **Canal** : warm intro / DM / event physique ?

## Sources

| Source | URL | Pertinence |
|---|---|---|
| LinkedIn | <URL complète, jamais un slug tronqué> | ⭐⭐⭐ |
| Company website | <URL> | ⭐⭐⭐ |
| X / Twitter | @<handle> | ⭐⭐ |
| Podcast 1 | <URL> | ⭐⭐⭐ |
| Blog / Substack | <URL> | ⭐⭐ |
| ... | ... | ... |

**Confidence level** : haute (5+ sources) / medium (3-4) / faible (<3).
```

### Étape 5 - Assigner un profil de séduction (color tag)

**Grille de lecture = [[synthesis-surrounded-by-idiots-2026-06-15]] (DISC 4 couleurs).** Placer la personne sur les 2 axes du livre — *extraverti vs introverti* (parle fort/vite et prend de l'espace ?) et *orienté tâche vs relation* (centré sur le quoi/les faits, ou sur le qui/les gens ?) — pour déduire la couleur dominante au lieu de deviner. Rappel des cases : Extraverti+tâche = 🔴 Rouge, Extraverti+relation = 🟡 Jaune, Introverti+tâche = 🔵 Bleu, Introverti+relation = 🟢 Vert. La plupart des gens sont des **combinaisons** (Rouge-Bleu, Jaune-Vert…) — nommer la dominante + la secondaire si lisible.

Basé sur l'analyse de la section 5 (Personnalité & style), assigner UNE des 4 couleurs (référencer [[concept-profil-rouge]] / [[concept-profil-jaune]] / [[concept-profil-vert]] / [[concept-profil-bleu]]) :

- **Rouge** : ambition, intensité, dominance, ego visible, leader public, tranchant, "compete to win"
- **Jaune** : énergie sociale, conviction, créatif, expressif, storyteller, vendeur né, charisma high
- **Vert** : stabilité, fiabilité, profondeur, écoute, builder discret, qualité over quantity, long-term thinker
- **Bleu** : analytique, structuré, exigeant, intellectuel, méthodique, fact-based, données obsessé

**Marquer comme [inférence à confirmer]** systématiquement. le propriétaire valide ou ajuste.

### Étape 6 - Surface l'ingest summary en chat

Format court (pas duplicate la fiche) :

```
## Researched : <name>

**Draft** : `_outputs/person-<slug>.md`

**Sources used** : LinkedIn ✅ / X ✅ / 1 podcast ✅ / Crunchbase ✅ / blog ❌ non trouvé

**Confidence level** : medium (4 sources solides, blog perso non trouvé)

**Seduction profile [inférence]** : Rouge (dominance + ambition publique). À confirmer.

**Seduction profile [inférence]** : <couleur> (+ secondaire si combo). Levier signature à déployer : <le levier calibré>.

**🎯 Ce que tu veux d'elle (l'ask) + comment l'amener** : <l'objectif ancré sur tes missions (Kalent/SF/content) + le pont conversationnel, cf. section 6>

**Top 3 angles d'approche** :
1. Référencer son thread Twitter du <date> sur <topic> comme opener
2. Connexion commune <X> (cf. ton réseau)
3. Mentionner ton expérience Mate sur <angle pertinent> pour montrer track record

**Hooks récents** :
- <Hook 1 court>
- <Hook 2 court>
- <Hook 3 court>

**Ce qui pourrait te déclencher un push back** : <warning si applicable, ex : "cette personne a critiqué publiquement les founders qui pivotent trop, attention à ton pitch Mate">

**Next move** :
- Lire le draft dans `_outputs/`
- "Commit" → move vers `wiki/people/`
- "Modify X" → révision
- "Re-research with focus on <axe>" → deuxième pass plus profond
```

### Étape 7 - Wait approval

Output-before-write strict. Ne JAMAIS bouger le fichier vers `wiki/people/` avant que le propriétaire dise "commit it" ou équivalent.

### Étape 8 - Sur commit

1. Move `_outputs/person-<slug>.md` → `wiki/people/person-<slug>.md`
2. **SF target list = ROUTING, pas du détail.** Si la personne est à SF, l'ajouter à `wiki/projects/project-founders-sf-target-list.md` comme **une ligne de table** (nom, rôle, couleur, contexte/angle court, statut, **lien vers la fiche**). **NE PAS inliner le détail de la fiche dans la page SF** : le détail vit dans `person-<slug>`, la page SF ne fait que **router** vers les fiches (principe inline/hub). Juste assez de contexte pour rediriger.
3. Update `_outputs/registre-conseils-actifs.md` si pertinent.

## Mode express : 10 minutes avant un call ou un event

Quand le propriétaire dit "j'ai un call dans 20 min avec X" ou "je vais à un event, il y aura Y", pas de fiche complète. Version courte, livrée en un bloc :

1. **Qui c'est en une ligne** (rôle + boîte + un chiffre).
2. **Un fait business récent** daté (un post, une levée, un lancement).
3. **Un fait humain** (sport, formation, ville, une galère qu'il raconte).
4. **Le point commun** avec le propriétaire, nommé.
5. **La question à poser** dans les 5 premières minutes, celle que personne d'autre ne lui pose.
6. **Ce qu'il ne faut PAS dire.**

C'est le minimum vital et ça suffit à changer la qualité de l'échange. Rappel au propriétaire quand c'est pertinent : **10 minutes de recherche avant un rendez-vous important, c'est le meilleur ratio effort/impact de sa semaine.**

## Hard rules

1. **Output-before-write strict** : draft à `_outputs/` toujours, jamais directement à `wiki/people/`.
2. **Minimum 3 sources distinctes** cross-référencées. Si moins → flag confidence faible.
3. **Multiple passes obligatoires** : pas se limiter au premier lien. Au minimum 6 sources tentées (LinkedIn / company / Twitter / podcast / blog / Instagram).
4. **Distinguer ✅ vérifié de [inférence] systématiquement** dans la fiche.
5. **Ne jamais inventer** : "non trouvé" si info absente.
6. **Citations directes priorisées** : préférer verbatim quotes pour les sections thèse + personnalité (permet au propriétaire de capter le ton).
7. **Pas de wiki/people/<subfolder>/** : keep schema compliance. Utiliser `tags: [sf-target]` frontmatter pour catégorisation.
8. **Profil de séduction = [inférence] toujours**. le propriétaire confirme ou ajuste.
9. **Wiki-lint compliance** : slug = filename, frontmatter required fields présents, wikilinks `[[type-slug]]` form.
10. **Sources Reddit bloquées** : ne pas tenter, c'est inaccessible.
11. **LinkedIn pages perso** : accès limité. Compenser avec posts publiquement repris ailleurs.
12. **Fiche SYNTHÉTISÉE** : recherche riche mais claire et condensée, pas 17 pages, pas de redite. "Comment l'aborder" = UNE section, pas trois.
13. **Liens cliquables complets, toujours** : l'URL LinkedIn en frontmatter `linkedin:` ET en tête de fiche ET dans la table Sources. Idem site perso, Substack, X, calendrier de réservation. Jamais un handle ou un slug tronqué : le propriétaire doit pouvoir cliquer depuis n'importe où.
14. **Section "Le côté humain" obligatoire** : une fiche sans point commun humain nommé est incomplète, même si la recherche business est parfaite. Si le perso est introuvable, l'écrire et interdire le bluff.
15. **Miroir Notion** : à chaque commit d'une fiche dans `wiki/people/`, mettre à jour la ligne correspondante dans la base Notion "People — miroir du brain" (propriétés + contenu complet de la page). Ne JAMAIS écraser les colonnes `Statut` et `Mes notes`, elles appartiennent au propriétaire.
16. **SF target list = routing only** : la page SF ne contient PAS le détail des fiches, juste une ligne de table + contexte court + lien qui redirige vers `person-<slug>` (principe inline/hub).
17. **Encadré "Never Eat Alone" en haut de chaque page Notion** : toute fiche poussée dans "People — miroir du brain" démarre par un callout `🍽️ Never Eat Alone`, **5 puces d'une ligne** (gabarit ci-dessous). C'est la couche ACTION du call : la fiche dit qui il est, l'encadré dit quoi faire. **Règle de forme absolue : court.** Demandé par le propriétaire le 2026-08-24, sur les deux premières fiches de test.

18. **Journal de meeting sur chaque page Notion** : la base "People — miroir du brain" porte une colonne **`Meeting`** (type date) = quand le propriétaire a rencontré la personne. Et chaque page porte, sous l'encadré Never Eat Alone, un **titre 3 dépliant** `### 🗓️ Meeting — <date ou "pas encore rencontré">` contenant trois parties : **Ma préparation avant le call** (**écrite par le propriétaire**, je ne fais que la coller quand il me l'envoie, je ne la rédige pas à sa place), **Résumé du meeting** (le compte rendu Granola qu'il envoie après) et **Le follow-up à envoyer dans les 24h** (que j'écris, cf. règle 19). Quand un meeting a lieu : remplir la colonne date, renommer le toggle avec la date, coller la prep et le résumé dedans, et passer `Statut` sur "Rencontré" seulement si le propriétaire le dit. Plusieurs rencontres = un toggle par date, le plus récent en haut.

19. **Follow-up automatique après chaque meeting** : dès que le propriétaire m'envoie le résumé d'un rendez-vous, j'écris le follow-up **sans qu'il le demande**, et je le range dans le toggle du meeting. Procédure et registre : section "Le follow-up après meeting" ci-dessous.

## Le follow-up après meeting (Never Eat Alone, ch.13)

Déclencheur : **le propriétaire m'envoie le compte rendu d'un rendez-vous.** Je produis le follow-up tout de suite, je ne le propose pas.

**Pourquoi ça compte :** presque personne ne relance bien. Le faire correctement suffit à passer devant la grande majorité des gens que cette personne a rencontrés cette semaine-là. La fenêtre est de 12 à 24 heures.

**Ce que je livre, dans cet ordre :**

1. **Le message, en texte brut, prêt à copier-coller.** Canal = celui de la fiche (DM LinkedIn le plus souvent, sinon mail). 7 lignes maximum, un paragraphe par idée.
2. **Les engagements pris des deux côtés**, listés : ce que le propriétaire a promis de faire, ce que la personne a proposé de faire. C'est ce qui rend la relance suivante naturelle.
3. **La relance à 30 jours** : la date, et la seule phrase qu'elle doit contenir. **Elle n'est plus à mettre dans l'agenda à la main** : l'événement récurrent "Session relance réseau" (dimanche 9h-10h, une semaine sur deux) est alimenté automatiquement par `~/Code/relance-network/relance.sh` (LaunchAgent `com.jules.relance-network`). Il suffit que la date et l'engagement soient écrits dans le toggle meeting de la fiche Notion, le script les y lira.

**Comment le message est écrit :**

- Il commence par un remerciement court et simple.
- Il reprend **un moment précis de la conversation** : une phrase qu'elle a dite, une blague, un exemple qu'elle a donné. Jamais un résumé générique du call, sinon le message ressemble à tous les autres.
- Il redit **ce que le propriétaire va faire pour elle**, en premier, avec un délai. Il ne rappelle jamais ce qu'elle doit faire pour lui : si elle a promis quelque chose, on le mentionne comme un fait joyeux, pas comme une relance.
- Il remercie nommément la personne qui a fait l'intro, quand il y en a eu une.
- Il se termine sur une porte ouverte concrète, pas sur "au plaisir d'échanger".

**La voix (identique au registre DM de `bridge-before-cold`) :** mots simples, phrases courtes, texte brut sans liste ni blockquote, `:)` et `!` assumés avec un espace avant, zéro em-dash, zéro tournure soutenue. On ne cite pas ses posts, on ne fait pas de compliment technique appuyé, ça sonne écrit par une IA.

**Le calibrage par couleur DISC :** 🔴 Rouge → très court, le livrable et la date, rien d'autre. 🟢 Vert → plus chaleureux, on prend le temps, on ne pousse à rien. 🟡 Jaune → enthousiaste, on renvoie l'énergie du call. 🔵 Bleu → précis, on récapitule proprement ce qui a été dit.

**Le mot manuscrit :** quand la personne compte vraiment et que le propriétaire a son adresse, proposer une carte écrite à la main plutôt qu'un message. C'est rare aujourd'hui, donc ça marque.

20. **Double entrée Notion : People + Pro Network.** Toute personne qui entre dans la base "People — miroir du brain" entre AUSSI dans la base **Pro Network** (l'identifiant `collection://` de la base vit dans `config.local.md`, jamais en dur ici). Remplir le maximum de colonnes : `Company`, `CITY`, `Expertise`, `Sector`, `Met in`, `URL` (LinkedIn), `Comments` (3 lignes denses : rôle, chiffres, pourquoi elle compte pour le propriétaire). **Vérifier d'abord qu'elle n'y est pas déjà** (la base compte des dizaines de contacts, parfois mal orthographiés, une consonne doublée en trop suffit à masquer un doublon) : on complète la ligne existante, on n'en crée pas une deuxième. Le contenu de la page Pro Network ne recopie pas la fiche, il la **mentionne** (`<mention-page>`) : un seul texte, celui de la base People, donc zéro divergence possible.

## Gabarit de l'encadré "Never Eat Alone" (page Notion, tout en haut)

**Ce que l'encadré est, et ce qu'il n'est pas.** C'est une **liste d'éléments vrais** sur la personne, que le propriétaire pourra utiliser ou pas. Ce n'est **pas** un mode d'emploi du call. La préparation du rendez-vous, c'est **le propriétaire qui l'écrit**, dans le bloc "Ma préparation avant le call" du toggle meeting. Il me dira ensuite comment il veut jouer les choses. Ma part s'arrête à fournir la matière.

Rejet du 2026-08-24 : la version "quoi faire pendant le call" était *"impossible à placer dans le meeting"*. Une consigne du type "je lui demande X puis je dis Y" ne survit pas à une vraie conversation.

Callout `<callout icon="🍽️" color="<couleur DISC>_bg">`, titre **Never Eat Alone — les éléments à avoir en tête avec \<prénom\>**, puis 5 à 6 puces, chacune un élément avec sa preuve.

1. **🧩 Ce qui recoupe directement le sujet du propriétaire** - une phrase, une thèse ou une position publique de la personne qui rejoint ce que le propriétaire construit. Citée telle qu'elle l'a dite.
2. **⚙️ Son process ou son métier, en détail chiffré** - de quoi poser une question précise plutôt qu'une question de principe.
3. **📈 Ce qu'elle a fait que le propriétaire doit faire** - l'expérience transférable, avec les chiffres.
4. **❤️ Le terrain humain** - ce qu'ils ont vécu ou pensent pareil, hors business.
5. **🎁 Ce que le propriétaire peut lui donner qui a de la valeur POUR ELLE** - dans sa monnaie à elle, pas dans ce que le propriétaire sait faire.
6. **⚠️ Ce qu'il ne faut pas faire** - les 2 ou 3 pièges propres à cette personne.

### Règles de fond, non négociables

- **Ne jamais proposer un service dont la personne n'a rien à faire.** Erreur commise le 2026-08-24 : j'ai proposé au propriétaire d'offrir à Anil une analyse de son contenu LinkedIn, alors qu'Anil poste une fois par mois et ne s'y intéresse pas. Verdict du propriétaire : *"faut pas non plus dire des conneries"*. Avant de mettre un cadeau dans la puce 5, vérifier que la personne en a réellement besoin **maintenant**, et le dire si c'est à confirmer.
- **Chaque élément est sourcé.** Un chiffre, une phrase, une date. Si je ne peux pas dire d'où ça vient, ça sort de l'encadré.
- **Aucune consigne de déroulé.** Pas de "je commence par", pas de "à la fin je demande". Ce n'est pas mon rôle.

### Règle d'écriture, non négociable (le propriétaire, 2026-08-24)

Il a rejeté une version pour illisibilité. Le reproche exact : *"tes formulations de phrase font que c'est incompréhensible, on n'en capte rien"*.

- **Phrases complètes, sujet-verbe-complément.** Jamais de fragments télégraphiques ("Gratuit, avant l'ask", "Le test API seulement après, jamais avant").
- **Jamais d'allusion.** Si le sens dépend d'un contexte qui vit plus bas dans la fiche, la phrase est ratée.
- **Pas de jargon interne** dans l'encadré : ni "l'ask", ni "le terrain", ni "la courbe", ni les numéros de chapitres du livre.
- **La clarté passe avant la brièveté.** Deux phrases lisibles valent mieux qu'une ligne cryptique.

## Limitations à acknowledger honnêtement

Communiquer ces limites au propriétaire dans l'ingest summary si pertinent :
- Reddit bloqué (no skip)
- LinkedIn pages perso souvent protégées (utiliser ce qui est public)
- X / Twitter feeds entiers pas scrollables (URLs spécifiques OK)
- Crunchbase / PitchBook gated derrière paywall (utiliser ce qui est public)

## Cas particulier : profil discret

Si la personne est peu publique (pas de blog, pas de podcast, pas de Twitter actif), la fiche sera nécessairement plus light. Dans ce cas :
- Compenser avec interviews ou mentions par d'autres people que tu trouves
- Demander au propriétaire de fournir une intro ou un email + brief s'il en a
- Marquer la fiche "low public footprint, request intro chaude vs cold approach"

## Example invocation

**User** : "Research <Prénom Nom>, founder de <Boîte>, je veux le rencontrer à SF"

**Skill flow** :
1. Pre-flight : OK
2. Cross-reference brain : la personne est déjà mentionnée dans deux notes du vault, dont une qui en fait une cible
3. WebSearch "<Prénom Nom> <Boîte> founder"
4. WebFetch le site de la boîte, page about, plus les billets de blog
5. WebSearch "<Prénom Nom> twitter"
6. WebFetch threads spécifiques
7. WebSearch "<Prénom Nom> podcast" sur les deux ou trois podcasts de son secteur
8. WebFetch 2 podcast notes
9. WebSearch "<Prénom Nom> blog"
10. Synthesize en draft `_outputs/person-<slug>.md`
11. Assign profil [inférence] = Bleu (analytique, fondateur tech, structured thinker)
12. Surface summary in chat
13. Wait commit

## Skill version

v0.4 (2026-08-24) - **encadré "Never Eat Alone" obligatoire en haut de chaque page Notion** (hard rule 17) : la couche ACTION du call, tirée des notes de lecture du propriétaire. Format arrêté après deux rejets du propriétaire le même jour : **5 puces de 1 à 2 phrases COMPLÈTES** (ce que je veux obtenir · le détail à placer · le terrain commun · ce que je lui apporte · ce que je demande en 4 étapes). Follow-up, "call isolé", "networker relou" et références de chapitres retirés. Surtout : **règle d'écriture ajoutée** après son second retour ("incompréhensible, on n'en capte rien") - phrases complètes, verbe à la première personne, zéro fragment télégraphique, zéro allusion. Enfin, après un troisième retour, **l'encadré change de nature** : il ne dit plus quoi faire pendant le call (*"impossible à placer"*), il donne des **éléments vrais et sourcés**, la préparation restant écrite par le propriétaire lui-même. Avec l'interdiction de proposer un service dont la personne n'a rien à faire. Plus la **hard rule 20** (toute personne entre aussi dans la base Pro Network, tags remplis au maximum, page liée et pas recopiée) et la **hard rule 18** (colonne `Meeting` + titre 3 dépliant "🗓️ Meeting" avec la prep avant et le résumé Granola après) et la **hard rule 19** : follow-up écrit automatiquement dès que le propriétaire envoie un compte rendu de meeting, dans les 24h, avec les engagements des deux côtés et la relance à 30 jours.
v0.3 (2026-08-22) - **doctrine du point commun humain** ajoutée par le propriétaire : Pass 6 devient "LE CÔTÉ HUMAIN" (passions, défis, formation, galères, sources faciles type site de boîte / presse / alumni), nouvelle **section 6 obligatoire** dans la fiche, règle "l'aisance vient de la préparation" (Churchill), interdiction de bluffer quand le perso est introuvable. Plus : **liens LinkedIn complets et cliquables partout** (frontmatter + tête de fiche + Sources), **miroir Notion** à chaque commit, et un **mode express 10 minutes** pour la prep de dernière minute.
v0.2 (2026-06-26) - sections 6/7/8 fusionnées en UNE section "Comment l'aborder" synthétisée (couleur + pourquoi + leviers de séduction + ouvertures/hooks + service à rendre + pont vers l'ask + sortie/follow-up) ; recherche riche mais condensée (pas un pavre) ; SF target list = routing only (lien, pas détail inliné). Couleur DISC ([[synthesis-surrounded-by-idiots-2026-06-15]]) + leviers ([[synthesis-art-of-seduction-2026-06-15]]) câblés Étapes 5-6.
v0.1 - brain-starter custom skill pour le propriétaire' SF research operations + tout meeting founder à venir. Créé 2026-06-16.

## Triggers system-level (inscrits dans CLAUDE.md aussi)

Quand le propriétaire me dit "je vais rencontrer X" / "j'ai un meeting avec X demain" / "prep-moi sur X", invoquer ce skill automatiquement avant tout brainstorm meeting prep.
