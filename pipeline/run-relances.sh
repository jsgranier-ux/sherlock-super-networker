#!/bin/bash
# Remplissage de la session de relances du dimanche matin.
# Tourne a 7h45, une heure et quart avant la session de 9h00.
# Se lance a la main, ou via launchd (voir pipeline/launchd-relances.plist.example).
# Journal : pipeline/journal/relances-AAAA-MM-JJ.log
#
# Le dossier est deduit de l'emplacement du script, il n'y a rien a modifier.

set -uo pipefail

DOSSIER="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
JOURNAL="$DOSSIER/pipeline/journal"
mkdir -p "$JOURNAL"
FICHIER="$JOURNAL/relances-$(date +%F).log"

cd "$DOSSIER" || exit 1

if [ ! -f "$DOSSIER/config.local.md" ]; then
  echo "config.local.md absent. Ouvre le dossier avec Claude Code et lance /setup-network." >&2
  exit 1
fi

{
  echo "===== $(date '+%F %T') ====="
} >> "$FICHIER"

claude -p --permission-mode acceptEdits "$(cat <<'PROMPT'
Remplissage de la session de relances du dimanche. Lis d'abord config.local.md,
puis invoque le skill meeting-followup et suis sa section "La session du
dimanche".

Dans l'ordre :

1. Lis la section Reunions de config.local.md pour connaitre le calendrier de
   travail, le titre de la session de relances et son identifiant de serie.
   Aucune session declaree, ecris-le dans le journal et arrete-toi la.
   Regarde ensuite s'il y a une occurrence de cette serie aujourd'hui. La serie
   est bimensuelle, donc un dimanche sur deux n'en a pas. Aucune occurrence
   aujourd'hui, ecris-le dans le journal et arrete-toi la, n'ecris rien.

2. Recupere l'eventId exact de l'occurrence du jour avec list_events. Ne le
   fabrique jamais de tete, l'horodatage UTC bouge avec l'heure d'hiver.

3. Recupere les personnes a relancer :
   python3 pipeline/relances.py du --session AAAA-MM-JJ
   ou AAAA-MM-JJ est la date d'aujourd'hui.

4. Ecris la description de l'OCCURRENCE, jamais celle de la serie. Ecrire dans
   la serie ecraserait toutes les sessions a venir. Une entree par personne :
   son nom, la date du call, le lien vers sa fiche Notion, et l'angle de
   relance. Signale celles qui sont marquees [en retard], elles viennent d'une
   session precedente non traitee.

5. Personne a relancer cette quinzaine, ecris-le noir sur blanc dans
   l'occurrence plutot que de laisser la description generique.

6. Ecris un compte rendu de 3 lignes maximum a la fin.

Ne marque jamais une relance comme faite de ta propre initiative. C'est une
proposition, le proprietaire est libre de ne rien faire. Et n'envoie jamais un
message a qui que ce soit.
PROMPT
)" >> "$FICHIER" 2>&1

echo "===== fin $(date '+%F %T') =====" >> "$FICHIER"
