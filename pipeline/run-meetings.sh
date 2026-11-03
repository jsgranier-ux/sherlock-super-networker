#!/bin/bash
# Passage du soir sur les reunions du jour.
# Se lance a la main, ou via launchd (voir pipeline/launchd-meetings.plist.example).
# Journal : pipeline/journal/meetings-AAAA-MM-JJ.log
#
# Le dossier est deduit de l'emplacement du script, il n'y a rien a modifier.

set -uo pipefail

DOSSIER="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
JOURNAL="$DOSSIER/pipeline/journal"
mkdir -p "$JOURNAL"
FICHIER="$JOURNAL/meetings-$(date +%F).log"

cd "$DOSSIER" || exit 1

if [ ! -f "$DOSSIER/config.local.md" ]; then
  echo "config.local.md absent. Ouvre le dossier avec Claude Code et lance /setup-network." >&2
  exit 1
fi

{
  echo "===== $(date '+%F %T') ====="
} >> "$FICHIER"

claude -p --permission-mode acceptEdits "$(cat <<'PROMPT'
Passage du soir sur les reunions du jour. Lis d'abord config.local.md, puis
invoque le skill meeting-followup et suis-le du debut a la fin.

Dans l'ordre :

1. Recupere les comptes rendus des reunions d'aujourd'hui, depuis la source
   declaree dans la section Reunions de config.local.md. Aucune source
   disponible, ecris-le dans le journal et arrete-toi la. N'invente jamais un
   compte rendu, et ne deduis jamais d'un evenement de calendrier ce qui s'est
   dit pendant le call.

2. Pour chaque participant qui n'est pas le proprietaire, et qui n'est pas un
   notetaker automatique : apparie-le a la base par Email, puis URL LinkedIn,
   puis nom, puis prenom seul. Doute sur l'appariement, ne cree rien et
   notifie.

3. Personne absente de la base : cree la fiche, recherche legere. Personne deja
   presente : mets la fiche a jour, et corrige explicitement ce que la
   recherche avait faux. Le call prime sur le web. N'ecris jamais dans
   Relationship to them, How close we are, How important they are, Met in,
   Last talk, Telephone.

4. Ecris le compte rendu date dans le corps de la page, le plus recent en haut,
   et le follow-up des 24h avec lui.

5. Pose la relance a J+30 pour chaque personne :
   python3 pipeline/relances.py ajouter --nom ... --date-call ... --angle ...
   L'angle doit etre concret et repris du call.

6. Cree l'invitation de fin de journee sur le calendrier de travail. Son
   adresse, son fuseau, le titre et l'horaire sont dans la section Reunions de
   config.local.md, ne les devine pas. Une section par personne, avec le texte
   du follow-up pret a copier-coller. Aucun call aujourd'hui, aucune
   invitation.

7. Ecris un compte rendu de 5 lignes maximum a la fin.

Ne touche pas a la serie "Session relance reseau" ici. Elle est remplie par
pipeline/run-relances.sh, le dimanche a 7h45.

N'envoie jamais un message a qui que ce soit. Tu ecris, tu proposes, le
proprietaire envoie. Ne notifie le proprietaire que s'il y a une decision a
prendre : score manquant sur une personne nouvelle, appariement douteux, ou
contradiction entre le call et une de ses colonnes a lui.
PROMPT
)" >> "$FICHIER" 2>&1

echo "===== fin $(date '+%F %T') =====" >> "$FICHIER"
