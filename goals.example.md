# Les goals du propriétaire

Modèle vierge. Le vrai fichier est `goals.local.md`, il reste en local et il
n'est jamais poussé sur GitHub.

C'est le **Networking Action Plan** de Keith Ferrazzi, chapitre 3 de Never Eat
Alone, dans sa version utilisable par Sherlock. Le plan a trois parties, et les
trois doivent être remplies : les objectifs, les gens qui peuvent aider, et le
chemin pour les joindre. Un objectif sans personne en face reste un souhait.

**Dernière synchronisation : <AAAA-MM-JJ>**, depuis <le second brain, ou une
conversation avec le propriétaire>.

---

## La mission

<Une phrase. Ce que le propriétaire construit, et pourquoi lui. Si un second
brain est branché, elle s'y trouve déjà, on ne la réinvente pas.>

---

## Horizon 3 ans, <mois AAAA>

### Goal A : <l'objectif>

Mesure : <un chiffre et une date, sinon ce n'est pas un objectif>.
Source : <la page qui le porte>.

**Qui peut aider**, dans les colonnes de la base :
- `Expertise` dans (...) et `Sector` dans (...).
- `Expertise = Mentor` et `Relationship to them = Aspirational`, le board
  d'advisors personnel que le livre demande à l'étape 3.

### Goal B : <l'objectif>

Mesure : <...>. Source : <...>.

**Qui peut aider** : <...>

---

## Horizon 1 an, <mois AAAA>

### Goal A : <l'objectif>

Mesure : <...>. Source : <...>.

**Qui peut aider** : <...>

### Goal B : <l'objectif>

Mesure : <...>. Source : <...>.

**Qui peut aider** : <...>

---

## Horizon 3 mois, <mois AAAA>

### Goal A : <l'objectif>

Mesure : <...>. Source : <...>.

**Qui peut aider** : <...>

### Goal B : <l'objectif>

Mesure : <...>. Source : <...>.

**Qui peut aider** : <...>

---

## Comment Sherlock s'en sert

Router par expertise puis par secteur, sortir **1 à 3 profils au maximum**, et
toujours donner le **chemin d'intro chaud**, qui se lit dans `Met in`.

L'ordre des filtres, du plus discriminant au moins :

1. Le **goal** visé, qui donne le couple `Expertise` et `Sector`.
2. La **géographie**, `Location`, quand le goal est situé quelque part.
3. Le **chemin**, `Met in`, pour savoir si c'est chaud, tiède ou froid.
4. La **cadence**, `How important they are` croisé avec `Last talk`, qui dit qui
   est en retard. Un 5 se recontacte tous les mois, un 3 par trimestre, un 1 une
   fois par an (Never Eat Alone, chapitre 20).

Le gabarit de requête, avec l'identifiant de la base pris dans `config.local.md`
et nulle part ailleurs :

```sql
SELECT "Nom", "Company", "Expertise", "Sector", "Location", "Met in",
       "How important they are", "date:Last talk:start", "LKD"
FROM "<data source principale de config.local.md>"
WHERE "Expertise" IN (...) AND "Sector" IN (...)
ORDER BY "How important they are" DESC
```

**Une limite à annoncer plutôt qu'à masquer.** Un contact dont le `Sector` et
l'`Expertise` sont vides ne sortira d'aucune requête, même s'il est la meilleure
personne du réseau pour un goal.

---

## Ce qui n'est pas tranché

<Les questions ouvertes qui changent qui on cherche. Elles ne bloquent pas la
recherche, mais elles doivent être visibles, sinon on cherche les mauvais gens
avec assurance.>

---

## Mise à jour

À resynchroniser quand un horizon se rapproche ou quand une décision majeure
contredit le plan.
