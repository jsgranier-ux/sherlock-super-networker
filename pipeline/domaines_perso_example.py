# -*- coding: utf-8 -*-
"""Modele du cercle personnel. A copier en domaines_perso_local.py et remplir.

Le vrai fichier nomme les groupes d'amis du proprietaire et les endroits ou il
les a rencontres. Il reste en local, il n'est jamais pousse sur GitHub.

Le format est celui d'une entree de DOMAINES dans domaines.py :
(nom du domaine, secteurs Notion, expertises Notion, mots-cles, [(specialite, mots)])

Les mots-cles se cherchent, en minuscules et sans accent, dans les notes, la
boite, le point commun humain, l'expertise et le secteur de la personne. Ecrire
ici les tournures que le proprietaire emploie vraiment dans ses notes, sinon
rien ne matchera.
"""

CERCLE = ("Cercle personnel et amis", set(), {"Friend"},
 ["<une tournure de ses notes, ex : ami de <prenom>>",
  "<un groupe, ex : groupe <nom>>",
  "<un lieu de rencontre, ex : rencontre a <ville>>"],
 [("<Specialite, ex : le nom du groupe>", ["<mot-cle>"]),
  ("Vieux amis et autres", ["vieil ami", "vieille amie"])])
