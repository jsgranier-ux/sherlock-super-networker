---
name: meeting-followup
description: Transforme les comptes rendus de réunion du propriétaire en fiches à jour, en follow-ups prêts à envoyer, et en relances programmées. Crée la fiche Notion des personnes rencontrées qui n'y sont pas encore, corrige celles qui y sont, écrit le message des 24h, pose l'invitation de fin de journée, et met chaque personne en file pour une relance 30 jours plus tard. Invoquer quand le propriétaire dit "traite mes calls du jour", quand il colle un compte rendu de réunion, quand le passage automatique du soir se déclenche, ou le dimanche matin pour préparer la session de relances.
---

# meeting-followup

Le troisième skill du dossier. `enrich-person` remplit une fiche, `brain-sync`
tient le second brain, et celui-ci ferme la boucle : ce qui s'est dit pendant un
call finit dans la base, dans un message à envoyer, et dans le calendrier.

Il n'écrit **jamais** dans une autre base que celle de `config.local.md`, et il
**n'envoie jamais** un message. Il écrit, il propose, le propriétaire envoie.

## La source des comptes rendus

`config.local.md` a une section **Réunions** qui dit d'où viennent les comptes
rendus. Lire cette section avant tout.

Priorité, dans cet ordre :

1. **Le MCP déclaré dans la section Réunions** de `config.local.md`. C'est la
   source normale.
2. **Un compte rendu collé à la main** par le propriétaire dans la conversation.
   Il fait autorité sur tout le reste.
3. **Le calendrier**, pour retrouver l'heure du call, les participants et leur
   email quand le compte rendu ne les donne pas.

Si aucune source n'est disponible, le dire en une ligne et s'arrêter. Ne pas
inventer un compte rendu, ne pas déduire d'un événement de calendrier ce qui
s'est dit pendant le call. Un rendez-vous dans l'agenda prouve qu'il était
prévu, pas qu'il a eu lieu.

## Étape zéro, avant toute écriture

1. **Lire `config.local.md`.** Absent, s'arrêter et invoquer `setup-network`.
2. **Invoquer `brain-sync`** si la section Second brain est remplie. Le brain
   sait souvent déjà qui est la personne et ce qui la rend chaude, et il porte
   les red flags qu'il ne faut pas ignorer en écrivant un message.
3. **Lire `knowledge/never-eat-alone-concepts.md`**, chapitre du follow-up. La
   fenêtre est de 12 à 24 heures, et le message a une forme précise.

**Créer une personne, c'est la créer aux deux endroits.** Quand le brain est
branché, toute fiche Notion créée depuis un call s'accompagne par défaut de sa
fiche `person-*` dans le vault et de son indexation dans `pro-network.md`. On
invoque `brain-sync`, partie 2, dans la foulée. Un call produit toujours du
contexte sourcé, donc l'exception du stub vide ne s'applique jamais ici : après
un rendez-vous, les deux écritures partent ensemble, sans exception.

Le compte rendu lui-même devient une page `source-*` du vault, pas un paragraphe
de plus dans la fiche. C'est la règle d'altitude du brain, et `brain-sync` la
détaille.

## Le cas normal, et l'exception

Le cas normal, c'est que la personne **est déjà dans la base** avant le call,
parce que la préparation a eu lieu avant. On met alors la fiche à jour.

Le cas nouveau est l'exception : quelqu'un apparaît dans un call sans être dans
la base. On crée la fiche, et on fait une recherche **légère** par défaut.

### Identifier la personne

La procédure d'appariement de `enrich-person` s'applique sans changement, et
l'`Email` reste la clé :

1. Email identique, c'est la même personne.
2. Pas d'email, URL LinkedIn identique, c'est la même personne.
3. Ni l'un ni l'autre, chercher sur le nom, puis sur le **prénom seul**, puis
   sur la boîte.
4. Toujours pas sûr, **ne pas créer, ne pas fusionner, demander.**

Ignorer le propriétaire lui-même dans la liste des participants, et ignorer les
notetakers automatiques, qui apparaissent souvent comme un participant avec un
nom de robot.

## Recherche légère, le défaut

C'est le niveau par défaut sur une personne rencontrée en call. Le propriétaire
vient de lui parler pendant une heure, il en sait déjà plus que n'importe quelle
recherche web.

Ce qu'on remplit :

- `Nom`, `Email`, `Company`, `Location`, `Sector`, `Expertise`
- `LKD`, cherché avec `site:linkedin.com/in "Prénom Nom" <boîte>` et vérifié sur
  **deux** recoupements avant d'être écrit
- L'icône de ligne, le **drapeau de nationalité**, seulement si elle est établie
- `Notes on the relationship`, de trois à cinq lignes
- `Couleur` DISC, marquée [inférence], si le compte rendu donne assez de signal

Ce qu'on ne fait **pas** en recherche légère : l'archétype de séduction, le
parcours détaillé, la revue des posts, la chasse au point commun humain quand il
n'est pas déjà dans le compte rendu.

**Recherche détaillée** : seulement si le propriétaire la demande, ou si
`How important they are` vaut 4 ou 5. On bascule alors sur la grille complète de
`enrich-person`.

## Les colonnes du propriétaire, je les demande

Sur toute personne nouvellement créée, je remplis mes colonnes, puis **je lui
demande les siennes**. Sans le score, je n'ai aucun moyen de calibrer la
profondeur du travail, et une fiche enrichie que rien ne permet de prioriser ne
sert pas à grand-chose.

**Un seul lot, un tableau compact, toutes les personnes du jour d'un coup.**
Jamais une question par personne, jamais une question par colonne.
`brain/_system/domains.md` est explicite là-dessus, règle 5 : des questions de
qualité, peu nombreuses, pas de barrage.

Le tableau porte une ligne par personne, avec ce que j'ai déjà trouvé pour qu'il
réponde de mémoire :

| Personne | Boîte | Vu où | Important 1-5 | Proche | Relation |
|---|---|---|---|---|---|
| <Nom> | <boîte> | <call du JJ/MM> | ? | ? | <ma proposition> |

Ce que je demande, par ordre de priorité : `How important they are` d'abord, qui
est le seul à changer mon travail, puis `How close we are`, puis
`Relationship to them` et `Met in` que je **propose** et qu'il n'a plus qu'à
confirmer ou corriger.

En passage automatique, sans personne devant l'écran, le lot part en
`PushNotification` et la recherche profonde attend sa réponse. Le factuel, lui,
est déjà rempli.

**Limite connue de la base** : `How close we are` n'a qu'une seule option, `2`,
là où `How important they are` en a cinq. Tant que le propriétaire n'ajoute pas
les options manquantes dans Notion, sa réponse sur la proximité ne pourra pas
être écrite telle quelle. Le lui signaler une fois, pas à chaque lot.

## Le call fait autorité sur la recherche

C'est la règle la plus importante de ce skill.

Ce que la personne a dit d'elle-même pendant le call **prime sur tout ce que la
recherche web avait trouvé.** Une recherche est une hypothèse, un call est une
source directe.

Quand le compte rendu contredit ce qui est dans la fiche :

1. **Corriger la fiche**, ne pas empiler la nouvelle version à côté de
   l'ancienne.
2. **Dire ce qui a été corrigé** dans la note du meeting, en une ligne, avec
   l'ancienne valeur. Le propriétaire doit pouvoir voir que je me suis trompé,
   et sur quoi. Exemple : *"Correction, elle est CTO et pas VP Engineering,
   c'est elle qui l'a dit. La recherche du 12 août disait VP Engineering."*
3. **Ne jamais écraser une colonne du propriétaire** pour autant :
   `Relationship to them`, `How close we are`, `How important they are`,
   `Met in`, `Last talk`, `Téléphone` restent à lui, même si le call les
   contredit. Lui signaler, le laisser trancher.

**Exception `Last talk`, posée par Jules le 2026-09-18** : si un meeting avec la personne est prévu dans l'agenda, ou vient d'avoir lieu, je remplis `Last talk` avec la date du meeting, sans demander.

## Ce qu'on écrit dans la fiche

`Notes on the relationship` est un résumé court et stable, on ne l'allonge pas à
chaque call. Le détail daté va dans le **corps de la page**, le meeting le plus
récent en haut :

```
### 🗓️ Meeting du <AAAA-MM-JJ>

**Ce qui s'est dit**
<le résumé, dense, cinq à dix lignes, écrit pour être relu dans six mois par
quelqu'un qui n'était pas là>

**Ce que j'ai appris sur elle**
- <fait nouveau, sourcé sur le call>
- <correction de ce que la recherche disait, avec l'ancienne valeur>

**Ce que chacun s'est engagé à faire**
- <Propriétaire> : <engagement, avec le délai s'il a été dit>
- <Nom> : <engagement>

**Follow-up à envoyer dans les 24h**
<le message, en texte brut, prêt à copier-coller>

**Relance prévue le <AAAA-MM-JJ>**
<l'angle, en une phrase>
```

Le résumé doit être **lisible par moi plus tard**, c'est son but principal. Il
répond à trois questions : qui est cette personne, où en est la relation, et
qu'est-ce qui est en suspens entre elle et le propriétaire.

## Le follow-up des 24h

Écrit sans qu'on le demande, pour chaque personne, à chaque call.

Sa forme, tirée de `knowledge/never-eat-alone-concepts.md` :

1. Un remerciement court.
2. **Un moment précis** de la conversation, pas un résumé générique. C'est ce
   qui prouve qu'on était là.
3. **En premier**, ce que le propriétaire va faire pour l'autre, avec un délai.
   Avant toute demande.
4. Le remerciement nommé de celui qui a fait l'intro, s'il y en a un.
5. Une porte ouverte concrète pour la suite.

Le ton se calibre sur la `Couleur` :

- 🔴 **rouge** : très court, le livrable et la date, rien d'autre.
- 🟡 **jaune** : enthousiaste, on renvoie l'énergie qu'elle a mise.
- 🟢 **vert** : chaleureux, tempo lent, on ne pousse à rien.
- 🔵 **bleu** : précis, on récapitule proprement ce qui a été décidé.

**Voix du message : lire `knowledge/voix-messages.md` avant d'écrire.** C'est la
page qui porte le registre calibré du propriétaire, importé du skill
`bridge-before-cold` du vault et calé sur huit messages réels le 11 août 2026.
Elle gouverne le DM LinkedIn, l'email, le follow-up et la relance.

⛔ **Dans le chat, le message s'écrit en texte normal : pas de blockquote (`>`),
pas de ligne horizontale, pas d'encadré.** Demandé par Jules le 2026-09-16 : il
copie le message pour l'envoyer, et sinon il doit retirer les caractères à la
main. Vaut aussi pour les récaps qu'il envoie à son équipe sur Slack.

Le résumé, qui ne dispense pas de la lire : mots simples, phrases courtes, texte
brut sans liste ni blockquote, sept à huit lignes maximum, `:)` et `!` assumés
avec une espace avant, zéro em-dash, l'offre concrète avant la demande. On ne
cite pas ses posts et on ne complimente pas avec précision technique, c'est
l'erreur qui lui a fait dire *"c tellement IA"*.

Un point d'honnêteté : le registre est calé sur des **premiers contacts** en DM
LinkedIn. Le follow-up après un call est plus chaud, et l'email n'est pas
documenté du tout. La mécanique de surface transfère, la situation non. Écrire
en l'appliquant, et le signaler au propriétaire tant qu'il ne l'a pas corrigé
sur des cas réels.

Si le second brain porte des red flags sur cette personne, les respecter dans le
message. C'est exactement le moment où ils servent.

## La relance à J+30

Après avoir écrit le follow-up, poser la relance en file :

```bash
python3 pipeline/relances.py ajouter \
  --nom "Prénom Nom" \
  --date-call AAAA-MM-JJ \
  --angle "ce qu'il faut relancer, en une phrase" \
  --email "..." \
  --notion-url "https://..."
```

Le script calcule la date due, à trente jours du call, puis la **session du
dimanche** qui suit cette date. La personne n'apparaîtra dans aucune session
avant. C'est le point de la mécanique : on ne relance pas quelqu'un qu'on a vu
la semaine dernière.

**L'angle doit être concret et repris du call.** Pas "prendre des nouvelles".
Quelque chose comme *"elle cherchait un dev Rails senior pour octobre, demander
si le poste est pourvu"*, ou *"il devait me dire si le board validait le budget
outbound"*. Un angle vague donne une relance que le propriétaire ne fera pas.

S'il n'y a rien de concret à relancer, l'écrire tel quel plutôt que d'inventer
un prétexte : *"rien de concret en suspens, relance de courtoisie"*. Le
propriétaire arbitrera.

## L'invitation de fin de journée

Une fois toutes les personnes du jour traitées, créer **un seul événement** dans
le calendrier de travail. Son adresse, son fuseau, le titre de l'invitation et
son horaire sont dans la section **Réunions** de `config.local.md`, jamais
écrits en dur ici.

- Titre : celui que la configuration donne, de la forme `Follow-up du <JJ/MM>`
- Horaire : celui de la configuration, 18h30 à 19h00 par défaut
- Disponibilité : `AVAILABILITY_FREE`, ça ne bloque pas l'agenda
- Pas d'invité. C'est un pense-bête, pas une réunion.

Description, une section par personne :

```
<Nom>, <boîte>
Fiche : <url Notion>

<le texte du follow-up, prêt à copier-coller>

---
```

**S'il n'y a eu aucun call dans la journée, ne pas créer d'événement.** Un
calendrier plein d'invitations vides finit ignoré.

Si un événement `Follow-up du <JJ/MM>` existe déjà pour ce jour, le mettre à
jour au lieu d'en créer un second.

## La session du dimanche

Une invitation récurrente qui **existe déjà** dans le calendrier du
propriétaire, créée par lui. On l'adopte, on n'en crée pas une autre. C'est là
que les relances à J+30 remontent.

Son titre, son identifiant de série, son jour, son horaire et sa cadence sont
dans la section **Réunions** de `config.local.md`. **Les lire là, et nulle part
ailleurs.** Aucun identifiant de calendrier n'est écrit en dur dans ce skill.

- Remplissage à **7h45 le matin même**, comme sa description l'annonce déjà
- La configuration ne déclare pas de session de relances : le dire en une ligne
  et s'arrêter là, plutôt que d'en créer une

**Avant de créer quoi que ce soit dans le calendrier, chercher l'existant.** Une
recherche sémantique qui ne rend rien ne prouve rien, et échantillonner un ou
deux dimanches non plus, puisqu'une série bimensuelle a une semaine sur deux
vide. Chercher sur le titre exact avec `fullText`, sur une fenêtre d'au moins
six semaines, avant de conclure à une absence.

L'ancrage et la cadence sont aussi dans `pipeline/relances.json`, champs
`ancre_session` et `cadence_jours`. **Ils doivent rester d'accord avec la
récurrence du calendrier et avec `config.local.md`.** Si le propriétaire déplace la récurrence,
corriger le JSON dans la foulée, sinon les personnes tomberont dans des sessions
qui n'existent pas.

**Remplir l'occurrence, pas la série.** Une série récurrente n'a qu'une seule
description partagée, donc écrire dedans écraserait toutes les sessions. Il faut
viser l'occurrence du jour :

1. `list_events` sur la journée du dimanche visé, pour récupérer l'`eventId` de
   l'occurrence. Il a la forme `<identifiant de série>_<AAAAMMJJ>T<hhmmss>Z`,
   la série puis l'horodatage UTC de départ. **Ne jamais le fabriquer de
   tête**, l'heure UTC bouge avec le passage à l'heure d'hiver et l'identifiant
   deviendrait faux.
2. `update_event` sur cet identifiant précis.

Le contenu vient du script :

```bash
python3 pipeline/relances.py du --session AAAA-MM-JJ
```

Description de l'occurrence, une entrée par personne :

```
<Nom>, call du <JJ/MM>
Fiche : <url Notion>
À relancer : <l'angle>

---
```

Une personne marquée `[en retard]` par le script vient d'une session précédente
qui n'a pas été traitée. La garder, et le signaler.

**Le propriétaire est libre de ne rien faire.** Ce n'est pas une liste de
tâches, c'est une proposition. Ne jamais marquer une relance `fait` de sa propre
initiative. Il le dit, ou on ne touche à rien :

```bash
python3 pipeline/relances.py fait <id>
```

## Les deux passages automatiques

**Le soir, 20h00, tous les jours.** `pipeline/run-meetings.sh`, lancé par
launchd, voir `pipeline/launchd-meetings.plist.example`. Il fait le cycle
complet sur les calls du jour : identification, fiches, follow-ups, mise en file
des relances, invitation de fin de journée. Journal dans
`pipeline/journal/meetings-AAAA-MM-JJ.log`.

**Le dimanche, 7h45.** `pipeline/run-relances.sh`, voir
`pipeline/launchd-relances.plist.example`. Il remplit l'occurrence du jour de
`Session relance réseau`, une heure et quart avant qu'elle ne commence. Journal
dans `pipeline/journal/relances-AAAA-MM-JJ.log`.

Les dimanches sans session, c'est-à-dire une semaine sur deux, il constate qu'il
n'y a pas d'occurrence ce jour-là et il s'arrête sans rien écrire.

**Ne notifier le propriétaire que s'il y a une décision à prendre** : un score
manquant sur une personne nouvelle, un appariement douteux, ou une contradiction
entre le call et une de ses colonnes à lui. Pas de notification pour dire que
tout s'est bien passé.

## Règles dures

1. **Ne jamais envoyer un message.** On écrit, on propose, il envoie.
2. **Ne jamais inventer** ce qui s'est dit. Si le compte rendu est vague sur un
   point, le follow-up n'en parle pas.
3. **Ne jamais écraser une colonne du propriétaire**, même contredite par le
   call. Le signaler et le laisser trancher.
4. **Le call prime sur la recherche web**, et toute correction est dite
   explicitement avec l'ancienne valeur.
5. **Vérifier le doublon avant de créer une ligne.** Chercher sur le prénom seul
   avant de conclure à une absence.
6. **Un homonyme LinkedIn est pire qu'une case vide.** Deux recoupements ou rien.
7. **Recherche légère par défaut.** La détaillée se demande.
8. **Pas d'invitation de fin de journée les jours sans call.**
9. Zéro em-dash, ni dans les fiches, ni dans les messages, ni dans les
   invitations.

## Sortie en chat

Court, jamais une copie des fiches :

```
<N> call(s) traité(s) le <date>

<Nom> : fiche créée / mise à jour, follow-up écrit, relance le <date>
<Nom> : fiche mise à jour, 1 correction (<quoi>), follow-up écrit

Invitation "Follow-up du <JJ/MM>" posée à 18h30.
Prochaine session de relances : <date>, <N> personne(s) dedans.
À trancher par toi : <ce que je n'ai pas pu établir, ou rien>
```
