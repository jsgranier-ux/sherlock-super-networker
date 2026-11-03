#!/bin/bash
# UserPromptSubmit hook. Rappelle de lire le second brain avant de répondre.
# Ne dit rien si aucun second brain n'est configuré, pour ne pas polluer les
# installations qui n'en ont pas.
#
# Pour le désactiver : retirer l'entrée UserPromptSubmit de .claude/settings.local.json.

cd "$(dirname "$0")/../.." || exit 0

[ -f config.local.md ] || exit 0
grep -q "^## Second brain" config.local.md || exit 0
grep -A3 "^## Second brain" config.local.md | grep -q "Vault : \`/" || exit 0
[ -d brain ] || { echo "[BRAIN] Le lien brain/ est cassé. Le refaire avec le chemin de config.local.md avant tout travail sur une personne."; exit 0; }

cat <<'EOF'
[SECOND BRAIN - rappel systémique]
Si ce prompt touche une personne, une décision de réseau, ou un message écrit au nom du propriétaire, NE réponds PAS depuis le contexte auto-chargé ni depuis une mémoire. Mécanisme obligatoire :
1. Lire brain-map.local.md, la carte du vault.
2. GREP les mots-clés dans brain/wiki/ pour énumérer toutes les pages candidates. Le wiki est l'index, pas la carte.
3. DESCENDRE aux feuilles détaillées : la fiche person-* en entier, puis les sources qu'elle cite. Jamais s'arrêter au résumé.
4. Répondre CITÉ, en nommant la page.
Question profonde ou multi-pages : dispatcher un agent Explore sur brain/wiki/. Mémoire = pointeur, jamais donnée.
Écriture dans brain/wiki/ : passer par le skill brain-sync, suivre brain/_system/schema.md, rien dans brain/_system/.
EOF
