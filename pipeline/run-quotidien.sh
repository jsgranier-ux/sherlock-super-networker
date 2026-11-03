#!/bin/bash
# Passage quotidien sur le reseau pro.
# Se lance a la main, ou via launchd (voir pipeline/launchd.plist.example).
# Journal : pipeline/journal/AAAA-MM-JJ.log
#
# Le dossier est deduit de l'emplacement du script, il n'y a rien a modifier.

set -uo pipefail

DOSSIER="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
JOURNAL="$DOSSIER/pipeline/journal"
mkdir -p "$JOURNAL"
FICHIER="$JOURNAL/$(date +%F).log"

cd "$DOSSIER" || exit 1

if [ ! -f "$DOSSIER/config.local.md" ]; then
  echo "config.local.md absent. Ouvre le dossier avec Claude Code et lance /setup-network." >&2
  exit 1
fi

{
  echo "===== $(date '+%F %T') ====="
} >> "$FICHIER"

claude -p --permission-mode acceptEdits "$(cat <<'PROMPT'
Passage quotidien du reseau pro. Lis d'abord config.local.md pour savoir dans
quelle base Notion tu ecris, puis invoque le skill enrich-person et suis-le.

Dans l'ordre :

1. Si config.local.md declare une base de staging, la lire. Pour chaque ligne :
   cherche le doublon dans la base principale par E-mail, puis URL, puis nom,
   puis prenom seul. Complete la fiche existante ou cree la ligne.
   Ne retire la ligne du staging qu'une fois qu'elle est bien dans la base
   principale, et seulement apres l'avoir verifie.

2. Objectif de cette phase : le LinkedIn, rien d'autre.
   Pour les lignes sans LKD, cherche le profil avec
   site:linkedin.com/in "Prenom Nom" <boite ou ville>.
   Verifie deux recoupements (boite, ville, secteur, poste) avant d'ecrire.
   Un homonyme est pire qu'une case vide.

3. Ne refais jamais une recherche deja faite. Ignore les lignes qui ont deja un
   LKD. Ignore les noms presents dans pipeline/linkedin-introuvables.txt, et
   ajoute a ce fichier ceux que tu ne trouves pas aujourd'hui.

4. Traite au maximum 25 personnes par passage, par score decroissant
   (How important they are), pour rester raisonnable.

5. Ecris un compte rendu de 5 lignes maximum a la fin : combien traites depuis
   le staging, combien de LinkedIn trouves, combien d'introuvables, et les
   decisions que tu attends du proprietaire.

Ne notifie le proprietaire que s'il y a une decision a prendre : score manquant
sur une nouvelle personne, ou appariement douteux entre deux fiches.
PROMPT
)" >> "$FICHIER" 2>&1

echo "===== fin $(date '+%F %T') =====" >> "$FICHIER"
