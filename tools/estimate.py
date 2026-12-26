#!/usr/bin/env python3
"""Combien coûterait un dépôt s'il fallait le refaire avec une équipe humaine ?

    python3 tools/estimate.py ../Colibri --nom Capibara
    python3 tools/estimate.py ../Colibri --detail --json capibara.json

Pour refaire une ligne d'ETALONS, sur un clone complet du projet :
    git checkout $(git rev-list -1 --first-parent --before=2022-12-01 HEAD)
    python3 tools/estimate.py --etalon .

Ce que le chiffre veut dire : le salaire des développeurs d'une équipe qui
referait le même logiciel sans agent IA. Ce n'est ni l'argent dépensé, ni un
prix de vente.

Le calcul tient en trois étapes :
  1. compter les lignes utiles : ni tests, ni commentaires, ni lignes vides,
     ni accolades seules, ni code généré ou installé ;
  2. diviser par ce qu'un développeur produit vraiment en un mois. Ce rythme
     est mesuré sur huit projets open source (ETALONS), arrêtés fin novembre
     2022, avant les agents IA ;
  3. multiplier par le coût d'un mois de développeur en France.

Les tests ne sont pas payés à part : les équipes de référence en écrivaient
aussi, leur temps est déjà dans le rythme mesuré. Pareil pour les réunions,
les relectures et les corrections.

Limites : le design, la gestion de projet et la vente ne sont pas comptés. Les
huit projets sont des logiciels web ou des applications, donc le résultat est
moins sûr pour un jeu.
"""
import argparse
import collections
import datetime
import json
import os
import re
import statistics
import subprocess
import sys

# --------------------------------------------------------------------------
# 1. Projets de référence
#   Lignes utiles gardées, lignes utiles écrites au total, puis mois de
#   développeur selon le nombre de commits par semestre qui fait un temps
#   plein (12, 17 ou 24). Méthode : Robles et al. 2022, arXiv 2203.09898, qui
#   a trouvé des seuils de 12 à 24 sur cinq des six projets étudiés.
#   Chaque ligne se refait avec --etalon.
# --------------------------------------------------------------------------
ETALONS = {
    # nom: (gardées, écrites, mois à 12, mois à 17, mois à 24)
    "AppFlowy": (77472, 222525, 262, 217, 177),
    "Outline": (59611, 176791, 267, 232, 200),
    "Medusa": (72869, 118273, 311, 273, 239),
    "Hoppscotch": (37535, 155690, 362, 288, 235),
    "Cal.com": (65740, 180553, 433, 369, 318),
    "Directus": (94532, 207991, 586, 491, 413),
    "n8n": (383832, 591898, 636, 529, 442),
    "erxes": (334805, 1232171, 1074, 975, 880),
}

# Coût d'un mois : 218 jours travaillés par an, à la moyenne des tarifs Hays
# 2026 d'un développeur full stack (450, 515, 580 et 650 € selon l'expérience).
JOURS_PAR_MOIS = 218 / 12
TARIF_JOUR = (450 + 515 + 580 + 650) / 4

# --------------------------------------------------------------------------
# 2. Tri des fichiers
# --------------------------------------------------------------------------
CODE = set(".ts .tsx .js .jsx .mjs .cjs .vue .svelte .dart .java .kt .rs .go .py .gd "
           ".gdshader .php .sql .prisma .graphql .css .scss .html .sh".split())
DIESE = {".py", ".gd", ".sh"}

# Jamais écrit à la main, où que ce soit.
GENERE = re.compile(
    r"(^|/)(node_modules|vendor|generated|__generated__|\.yarn|locales?|i18n|translations|"
    r"fixtures|__snapshots__)/|"
    r"\.(min\.(js|css)|g\.dart|freezed\.dart|pb\w*\.(dart|go)|d\.ts|snap|stories\.\w+)$|"
    r"\.generated\.|openapi|swagger|/protobuf/", re.I)
# Noms ambigus : une sortie de compilation à la racine, mais du vrai code dans
# src/ (src/build/ est le mode construction d'un jeu).
HORS_SRC = {"dist", "build", "out", "target", "coverage", "public", "static", "assets", "docs",
            "doc", "www", "examples", "example", "starters", "addons", "migrations",
            "tenant-migrations"}
TEST = re.compile(
    r"\.(test|spec)\.\w+$|_test\.\w+$|"
    r"(^|/)(tests?|__tests__|__mocks__|e2e|integration[-_]tests?|cypress|playwright|gametest|bench)/|"
    r"(^|/)tools/(verify|shot|measure)_|(^|/)scenes/dev/", re.I)
SEULE = re.compile(r"[\[\]{}()<>;,/\s]+|(end|else|try|do)\s*\{?|\}\s*else\s*\{")
ROBOT = re.compile(r"\[bot\]|dependabot|renovate|greenkeeper|snyk|github-actions|semantic-release|"
                   r"crowdin|weblate|imgbot|allcontributors|-bot\b", re.I)


def git(repo, *args):
    r = subprocess.run(["git", "-C", repo, *args], capture_output=True)
    if r.returncode:
        sys.exit(f"git {args[0]} : {r.stderr.decode(errors='replace').strip()}")
    return r.stdout.decode("utf-8", "replace")


def genre(chemin):
    """'code', 'test', 'genere', ou None si ce n'est pas un fichier de code."""
    if os.path.splitext(chemin)[1].lower() not in CODE:
        return None
    dossiers = chemin.lower().split("/")[:-1]
    if GENERE.search(chemin) or ("src" not in dossiers and HORS_SRC.intersection(dossiers)):
        return "genere"
    return "test" if TEST.search(chemin) else "code"


def lire(repo, chemin):
    """(lignes utiles, commentaires, vides ou accolades) d'un fichier, ou None s'il est minifié."""
    try:
        with open(os.path.join(repo, chemin), "rb") as f:
            brut = f.read()
    except OSError:
        return None
    if b"\0" in brut[:2048] or (len(brut) > 4000 and len(brut) / (brut.count(b"\n") + 1) > 400):
        return None
    diese = os.path.splitext(chemin)[1].lower() in DIESE
    utiles = commentaires = vides = 0
    bloc = False
    for ligne in brut.decode("utf-8", "replace").splitlines():
        l = ligne.strip()
        if bloc:
            commentaires += 1
            bloc = "*/" not in l
        elif not l or SEULE.fullmatch(l):
            vides += 1
        elif l.startswith("#") if diese else l.startswith(("//", "*", "--", "<!--")):
            commentaires += 1
        elif not diese and l.startswith(("/*", "{/*")):
            commentaires += 1
            bloc = "*/" not in l
        else:
            utiles += 1
    return utiles, commentaires, vides


def compter(repo):
    c = collections.Counter()
    dossiers = collections.Counter()
    for chemin in git(repo, "ls-files", "-z").split("\0"):
        g = genre(chemin)
        if g is None:
            continue
        n = lire(repo, chemin)
        if n is None:
            continue
        c["total"] += sum(n)
        if g != "code":
            c[g] += sum(n)
            continue
        c["utiles"] += n[0]
        c["commentaires"] += n[1]
        c["vides"] += n[2]
        dossiers["/".join(chemin.split("/")[:-1][:3]) or "."] += n[0]
    return c, dossiers


# --------------------------------------------------------------------------
# 3. Mesure d'un projet de référence
# --------------------------------------------------------------------------
def mois_developpeur(repo, seuil):
    """Un développeur qui fait `seuil` commits sur six mois compte à plein temps ;
    en dessous, il compte au prorata. Les robots sont ignorés."""
    commits, alias = [], {}
    for ligne in git(repo, "log", "--no-merges", "--format=%an%x09%ae%x09%as").splitlines():
        nom, mail, jour = ligne.split("\t")
        if ROBOT.search(nom + mail):
            continue
        qui = alias.get(mail) or alias.get(nom.lower()) or nom.lower()
        alias[mail] = alias[nom.lower()] = qui
        commits.append((qui, datetime.date.fromisoformat(jour)))
    debut = min(j for _, j in commits)
    duree = (max(j for _, j in commits) - debut).days
    dernier = int(duree / 182.6)
    reste = max(1, duree / 30.44 - 6 * dernier)
    total = 0
    for (periode, _), n in collections.Counter(
            (int((j - debut).days / 182.6), qui) for qui, j in commits).items():
        mois = 6 if periode < dernier else reste
        total += mois * min(1, n / (seuil * mois / 6))
    return total


def lignes_ecrites(repo):
    """Lignes de code ajoutées dans tout l'historique. Les renommages ne comptent pas,
    ni les imports de plus de 3 000 lignes dans un seul fichier."""
    total = 0
    for ligne in git(repo, "log", "--no-merges", "-M", "-l20000", "--numstat", "--format=").splitlines():
        champs = ligne.split("\t")
        if len(champs) != 3 or champs[0] == "-":
            continue
        chemin = re.sub(r"\{[^{}]*? => ([^{}]*?)\}", r"\1", champs[2]).replace("//", "/")
        if genre(chemin.split(" => ")[-1]) == "code" and int(champs[0]) <= 3000:
            total += int(champs[0])
    return total


def etalon(repo):
    c, _ = compter(repo)
    part = c["utiles"] / (c["utiles"] + c["commentaires"] + c["vides"])
    ecrites = lignes_ecrites(repo) * part
    mois = [mois_developpeur(repo, s) for s in (12, 17, 24)]
    print(f'    "{os.path.basename(os.path.abspath(repo))}": ({c["utiles"]}, {ecrites:.0f}, '
          + ", ".join(f"{m:.0f}" for m in mois) + "),")


# --------------------------------------------------------------------------
# 4. Fourchette
# --------------------------------------------------------------------------
def rythmes():
    """Lignes utiles par développeur et par mois, dans les trois cas."""
    return {
        # Tout est juste du premier coup, au rythme de l'équipe la plus rapide.
        "basse": max(e / m24 for _, e, _, _, m24 in ETALONS.values()),
        # Tout est juste du premier coup, au rythme de l'équipe médiane.
        "centrale": statistics.median(e / m17 for _, e, _, m17, _ in ETALONS.values()),
        # Autant d'essais et de réécritures que l'équipe médiane.
        "haute": statistics.median(g / m12 for g, _, m12, _, _ in ETALONS.values()),
    }


EXPLICATION = {
    "basse": "équipe la plus rapide, sans rien réécrire",
    "centrale": "équipe médiane, sans rien réécrire",
    "haute": "équipe médiane, avec ses essais et ses réécritures",
}


def nb(n):
    return f"{n:,.0f}".replace(",", " ")


def euros(n):
    return f"{n / 1e6:.1f} M€" if n >= 1e6 else f"{nb(round(n / 1000))} k€"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("depot")
    ap.add_argument("--nom")
    ap.add_argument("--jour", type=float, default=TARIF_JOUR, help="tarif d'une journée de développeur (€)")
    ap.add_argument("--detail", action="store_true", help="montrer les dossiers qui pèsent le plus")
    ap.add_argument("--json", help="écrire le résultat dans ce fichier")
    ap.add_argument("--etalon", action="store_true", help="mesurer un projet de référence au lieu d'estimer")
    a = ap.parse_args()
    if a.etalon:
        return etalon(a.depot)

    nom = a.nom or os.path.basename(os.path.abspath(a.depot))
    c, dossiers = compter(a.depot)
    if not c["utiles"]:
        sys.exit("Aucune ligne de code trouvée.")
    prix_mois = a.jour * JOURS_PAR_MOIS

    print(f"\n{nom}\n")
    print(f"  {nb(c['total']):>11}  lignes dans les fichiers de code")
    for cle, texte in (("genere", "générées, copiées ou installées"), ("test", "de tests"),
                       ("commentaires", "de commentaires"), ("vides", "vides ou accolades seules")):
        print(f"  {'- ' + nb(c[cle]):>11}  {texte}")
    print(f"  {'= ' + nb(c['utiles']):>11}  lignes utiles\n")

    resultat = {}
    for cas, rythme in rythmes().items():
        mois = c["utiles"] / rythme
        resultat[cas] = {"lignes_par_mois": round(rythme), "mois_homme": round(mois, 1),
                         "cout_eur": round(mois * prix_mois)}
        print(f"  {cas:<9} {nb(c['utiles'])} / {nb(rythme):>5} lignes par mois = {nb(mois):>5} mois-homme"
              f"  ->  {euros(mois * prix_mois):>8}   ({EXPLICATION[cas]})")
    print(f"\n  Un mois de développeur : {JOURS_PAR_MOIS:.1f} jours à {nb(a.jour)} € = {nb(prix_mois)} €")

    if a.detail:
        print("\n  Où sont les lignes utiles :")
        for d, n in dossiers.most_common(15):
            print(f"    {100 * n / c['utiles']:5.1f} %  {nb(n):>9}  {d}")

    if a.json:
        with open(a.json, "w", encoding="utf-8") as f:
            json.dump({"nom": nom, "lignes": dict(c), "prix_mois": round(prix_mois), **resultat}, f,
                      ensure_ascii=False, indent=2)


if __name__ == "__main__":
    main()
