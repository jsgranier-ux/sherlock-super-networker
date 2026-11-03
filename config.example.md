# Configuration locale

Copier ce fichier en `config.local.md` et le remplir. `config.local.md` n'est
jamais poussé sur GitHub, il reste sur ta machine.

Le plus simple est de ne pas le remplir à la main : ouvre le dossier avec Claude
Code et lance `/setup-network`, il te pose les questions et écrit le fichier.

## Base principale, la source unique

- Nom : `<le nom de ta base Notion>`
- Data source : `collection://<id de la data source>`
- Page parente : `<url de la page Notion qui contient la base>`
- Vue de scan, sans quota : `view://<id de la vue>`

## Base de staging, la file d'attente

Facultative. C'est la base où tu déposes les nouvelles personnes avant qu'elles
entrent dans la base principale. Laisser vide si tu n'en veux pas.

- Nom : `<le nom de ta base de staging>`
- Data source : `collection://<id de la data source>`
- Page : `<url de la page>`
- Colonnes : `Nom`, `E-mail`, `URL`, `How close we are`, `How important they are`

## Bases gelées

Anciennes bases dont le contenu a été rapatrié. À ne plus jamais écrire.
Laisser vide s'il n'y en a pas.

## Propriétaire

- Prénom utilisé dans les fiches et les notifications : `<ton prénom>`
- Chemin du dossier : `<chemin absolu de ce dossier>`

## Second brain

Facultatif. Si tu tiens un second brain (un vault Obsidian, un dossier de notes
markdown), Sherlock peut le lire pour savoir qui tu es et ce que tu sais déjà de
chaque personne, et y écrire ce qu'il apprend. Laisser vide si tu n'en as pas.

- Vault : `<chemin absolu du vault>`
- Type : `<brain-starter, ou décris comment ton vault est rangé>`
- Accès depuis ce dossier : lien symbolique `brain/`, à créer avec
  `ln -sfn <chemin absolu du vault> brain`
- Carte du vault : `brain-map.local.md`, à remplir depuis `brain-map.example.md`

## Réunions

Facultatif. Absent, `meeting-followup` ne travaille que sur un compte rendu
collé à la main dans la conversation.

- Source des comptes rendus : `<nom du serveur MCP, ou "collé à la main">`
- Calendrier de travail : `<adresse du calendrier>`, fuseau `<IANA, ex Europe/Paris>`
- Invitation de fin de journée : `<titre>`, `<horaire>`
- Session de relances : `<titre>`, `<jour et horaire>`, cadence `<ex : une semaine
  sur deux>`, ancrée au `<AAAA-MM-JJ>`
- Identifiant de la série récurrente : `<id renvoyé par le calendrier>`. Il sert
  à retrouver l'occurrence du jour sans en créer une seconde. Laisser vide si la
  session n'existe pas encore.
- File d'attente des relances : `pipeline/relances.json`, délai de `<N>` jours
