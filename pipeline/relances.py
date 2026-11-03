#!/usr/bin/env python3
"""
File d'attente des relances a J+30.

Chaque personne avec qui le proprietaire a eu un call entre ici le soir meme,
avec l'angle de relance. Elle en ressort a la premiere session du dimanche qui
tombe au moins 30 jours apres le call.

La base Notion n'a pas de colonne de date de relance, et on ne modifie pas son
schema sans que le proprietaire le demande. La file vit donc ici, en local.

Le fichier de donnees est pipeline/relances.json. Le modele vierge est
pipeline/relances.example.json.

Usage :
    python3 pipeline/relances.py ajouter --nom "Marie Dupont" \\
        --date-call 2026-09-05 \\
        --angle "Elle cherchait un dev Rails senior, demander si le poste est pourvu" \\
        [--email marie@exemple.com] [--notion-url https://...] [--delai 30]

    python3 pipeline/relances.py session [--apres 2026-10-01]
    python3 pipeline/relances.py du [--session 2026-10-18] [--json]
    python3 pipeline/relances.py liste [--tout]
    python3 pipeline/relances.py fait <id> [<id> ...]
"""

import argparse
import json
import re
import sys
import unicodedata
from datetime import date, timedelta
from pathlib import Path

DOSSIER = Path(__file__).resolve().parent
FICHIER = DOSSIER / "relances.json"

# Dimanche d'ancrage de la cadence. Toutes les sessions sont a un multiple de
# cadence_jours de cette date.
ANCRE_DEFAUT = "2026-09-27"
CADENCE_DEFAUT = 14
DELAI_DEFAUT = 30


def charger():
    if not FICHIER.exists():
        return {
            "ancre_session": ANCRE_DEFAUT,
            "cadence_jours": CADENCE_DEFAUT,
            "delai_relance_jours": DELAI_DEFAUT,
            "entrees": [],
        }
    with FICHIER.open(encoding="utf-8") as f:
        donnees = json.load(f)
    donnees.setdefault("ancre_session", ANCRE_DEFAUT)
    donnees.setdefault("cadence_jours", CADENCE_DEFAUT)
    donnees.setdefault("delai_relance_jours", DELAI_DEFAUT)
    donnees.setdefault("entrees", [])
    return donnees


def enregistrer(donnees):
    with FICHIER.open("w", encoding="utf-8") as f:
        json.dump(donnees, f, ensure_ascii=False, indent=2)
        f.write("\n")


def lire_date(texte, etiquette):
    try:
        return date.fromisoformat(texte)
    except ValueError:
        sys.exit(f"Date invalide pour {etiquette} : {texte!r}. Format attendu AAAA-MM-JJ.")


def session_pour(jour, donnees):
    """Premiere session de la cadence qui tombe le jour donne ou apres."""
    ancre = lire_date(donnees["ancre_session"], "ancre_session")
    cadence = int(donnees["cadence_jours"])
    if jour <= ancre:
        return ancre
    ecart = (jour - ancre).days
    pas = (ecart + cadence - 1) // cadence
    return ancre + timedelta(days=pas * cadence)


def fabriquer_id(nom, date_call, entrees):
    base = unicodedata.normalize("NFKD", nom).encode("ascii", "ignore").decode()
    base = re.sub(r"[^a-z0-9]+", "-", base.lower()).strip("-") or "sans-nom"
    racine = f"{date_call}-{base}"
    existants = {e["id"] for e in entrees}
    if racine not in existants:
        return racine
    n = 2
    while f"{racine}-{n}" in existants:
        n += 1
    return f"{racine}-{n}"


def cmd_ajouter(args):
    donnees = charger()
    date_call = lire_date(args.date_call, "--date-call")
    delai = args.delai if args.delai is not None else int(donnees["delai_relance_jours"])
    du_le = date_call + timedelta(days=delai)
    session = session_pour(du_le, donnees)

    doublon = next(
        (
            e
            for e in donnees["entrees"]
            if e["statut"] == "en_attente"
            and e["nom"].strip().lower() == args.nom.strip().lower()
            and e["date_call"] == args.date_call
        ),
        None,
    )
    if doublon:
        print(f"Deja en file : {doublon['id']} (session du {doublon['session']}). Rien ajoute.")
        return

    entree = {
        "id": fabriquer_id(args.nom, args.date_call, donnees["entrees"]),
        "nom": args.nom,
        "email": args.email or "",
        "notion_url": args.notion_url or "",
        "date_call": args.date_call,
        "du_le": du_le.isoformat(),
        "session": session.isoformat(),
        "angle": args.angle,
        "statut": "en_attente",
        "pose_le": date.today().isoformat(),
    }
    donnees["entrees"].append(entree)
    enregistrer(donnees)
    print(f"{entree['id']} ajoute. Relance due le {entree['du_le']}, session du {entree['session']}.")


def cmd_session(args):
    donnees = charger()
    depart = lire_date(args.apres, "--apres") if args.apres else date.today()
    print(session_pour(depart, donnees).isoformat())


def cmd_du(args):
    donnees = charger()
    if args.session:
        cible = lire_date(args.session, "--session")
    else:
        cible = session_pour(date.today(), donnees)

    dus = [
        e
        for e in donnees["entrees"]
        if e["statut"] == "en_attente" and lire_date(e["session"], "session") <= cible
    ]
    dus.sort(key=lambda e: (e["du_le"], e["nom"].lower()))

    if args.json:
        print(json.dumps({"session": cible.isoformat(), "entrees": dus}, ensure_ascii=False, indent=2))
        return

    print(f"Session du {cible.isoformat()} : {len(dus)} relance(s)")
    for e in dus:
        retard = " [en retard]" if lire_date(e["session"], "session") < cible else ""
        print(f"\n  {e['nom']}{retard}")
        print(f"    call du {e['date_call']}, relance due le {e['du_le']}")
        print(f"    {e['angle']}")
        if e["notion_url"]:
            print(f"    {e['notion_url']}")
        print(f"    id : {e['id']}")


def cmd_liste(args):
    donnees = charger()
    entrees = donnees["entrees"]
    if not args.tout:
        entrees = [e for e in entrees if e["statut"] == "en_attente"]
    entrees = sorted(entrees, key=lambda e: (e["session"], e["nom"].lower()))
    print(f"{len(entrees)} entree(s)")
    for e in entrees:
        marque = "  " if e["statut"] == "en_attente" else "x "
        print(f"{marque}{e['session']}  {e['nom']:<28} {e['id']}")


def cmd_fait(args):
    donnees = charger()
    index = {e["id"]: e for e in donnees["entrees"]}
    for identifiant in args.ids:
        entree = index.get(identifiant)
        if entree is None:
            print(f"Inconnu : {identifiant}")
            continue
        entree["statut"] = "fait"
        entree["fait_le"] = date.today().isoformat()
        print(f"{identifiant} marque fait.")
    enregistrer(donnees)


def main():
    parseur = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sous = parseur.add_subparsers(dest="commande", required=True)

    p = sous.add_parser("ajouter", help="poser une relance apres un call")
    p.add_argument("--nom", required=True)
    p.add_argument("--date-call", required=True, help="AAAA-MM-JJ")
    p.add_argument("--angle", required=True, help="ce qu'il faut relancer, en une phrase")
    p.add_argument("--email", default="")
    p.add_argument("--notion-url", default="")
    p.add_argument("--delai", type=int, default=None, help="jours avant relance, 30 par defaut")
    p.set_defaults(fonction=cmd_ajouter)

    p = sous.add_parser("session", help="date de la prochaine session du dimanche")
    p.add_argument("--apres", default=None, help="AAAA-MM-JJ, aujourd'hui par defaut")
    p.set_defaults(fonction=cmd_session)

    p = sous.add_parser("du", help="qui relancer a une session donnee")
    p.add_argument("--session", default=None, help="AAAA-MM-JJ, prochaine session par defaut")
    p.add_argument("--json", action="store_true")
    p.set_defaults(fonction=cmd_du)

    p = sous.add_parser("liste", help="tout ce qui est en file")
    p.add_argument("--tout", action="store_true", help="inclure les relances deja faites")
    p.set_defaults(fonction=cmd_liste)

    p = sous.add_parser("fait", help="marquer une relance comme faite")
    p.add_argument("ids", nargs="+")
    p.set_defaults(fonction=cmd_fait)

    args = parseur.parse_args()
    args.fonction(args)


if __name__ == "__main__":
    main()
