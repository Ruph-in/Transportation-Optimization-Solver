
import csv
import math
import argparse

from pathlib import Path
from collections import defaultdict

import matplotlib.pyplot as plt


# ==================================================
# Configuration
# ==================================================

RACINE = Path(__file__).resolve().parent

FICHIER_RESULTATS = (
    RACINE / "resultats" / "mesures.csv"
)

DOSSIER_GRAPHIQUES = RACINE / "graphiques"

GRANDEURS = [
    ("theta_no", "Initialisation Nord-Ouest"),
    ("theta_bh", "Initialisation Balas-Hammer"),
    ("t_no", "Marche-pied apres Nord-Ouest"),
    ("t_bh", "Marche-pied apres Balas-Hammer"),
    ("total_no", "Temps total Nord-Ouest"),
    ("total_bh", "Temps total Balas-Hammer")
]


# ==================================================
# 1. Lecture des résultats expérimentaux
# ==================================================

def lire_resultats(chemin=FICHIER_RESULTATS):

    resultats = []

    with open(
        chemin, "r", encoding="utf-8", newline=""
    ) as fichier:

        lecteur = csv.DictReader(fichier)

        for ligne in lecteur:

            resultat = {
                "n": int(ligne["n"]),
                "essai": int(ligne["essai"])
            }

            for cle, titre in GRANDEURS:

                resultat[cle] = float(ligne[cle])

            resultat["rapport"] = (
                float(ligne["rapport"])
                if ligne["rapport"] else None
            )

            resultats.append(resultat)

    if not resultats:
        raise ValueError("Aucune mesure disponible.")

    return resultats


# ==================================================
# 2. Calcul des temps maximaux
# ==================================================

def calculer_maximums(resultats, grandeur):

    groupes = defaultdict(list)

    for resultat in resultats:

        valeur = resultat[grandeur]

        if valeur is not None:

            groupes[resultat["n"]].append(valeur)

    tailles = sorted(groupes)

    maximums = [
        max(groupes[n])
        for n in tailles
    ]

    return tailles, maximums


# ==================================================
# 3. Estimation de l'exposant de complexité
# ==================================================

def estimer_exposant(tailles, temps):

    # Recherche d'un modèle expérimental :
    # T(n) = a * n^k
    #
    # log(T(n)) = log(a) + k * log(n)

    points = [
        (math.log(n), math.log(t))
        for n, t in zip(tailles, temps)
        if n > 0 and t > 0
    ]

    if len(points) < 2:
        return None

    x = [point[0] for point in points]
    y = [point[1] for point in points]

    moyenne_x = sum(x) / len(x)
    moyenne_y = sum(y) / len(y)

    numerateur = sum(
        (xi - moyenne_x) * (yi - moyenne_y)
        for xi, yi in zip(x, y)
    )

    denominateur = sum(
        (xi - moyenne_x) ** 2
        for xi in x
    )

    if denominateur == 0:
        return None

    return numerateur / denominateur


# ==================================================
# 4. Création des six nuages de points
# ==================================================

def tracer_nuages_points(resultats):

    fig, axes = plt.subplots(
        3, 2, figsize=(12, 12)
    )

    for axe, (cle, titre) in zip(
        axes.flat, GRANDEURS
    ):

        x = [
            resultat["n"]
            for resultat in resultats
        ]

        y = [
            resultat[cle]
            for resultat in resultats
        ]

        axe.scatter(
            x, y,
            alpha=0.5,
            s=12
        )

        axe.set_title(titre)

        axe.set_xlabel("Taille n")

        axe.set_ylabel("Temps CPU (s)")

        axe.set_xscale("log")

        if all(valeur > 0 for valeur in y):
            axe.set_yscale("log")

        axe.grid(True, alpha=0.25)

    fig.suptitle(
        "Nuages de points des temps d'execution",
        fontsize=15
    )

    fig.tight_layout()

    chemin = DOSSIER_GRAPHIQUES / "nuages_points.png"

    fig.savefig(
        chemin, dpi=250, bbox_inches="tight"
    )

    plt.close(fig)


# ==================================================
# 5. Tracé des enveloppes supérieures
# ==================================================

def tracer_enveloppes(resultats):

    fig, axes = plt.subplots(
        3, 2, figsize=(12, 12)
    )

    print("\n===== COMPLEXITES EXPERIMENTALES =====")

    for axe, (cle, titre) in zip(
        axes.flat, GRANDEURS
    ):

        tailles, maximums = calculer_maximums(
            resultats, cle
        )

        exposant = estimer_exposant(
            tailles, maximums
        )

        axe.plot(
            tailles,
            maximums,
            marker="o",
            label="Temps maximal observe"
        )

        if exposant is not None:

            axe.set_title(
                f"{titre}\nExposant estime : {exposant:.2f}"
            )

            print(
                f"{titre} : k = {exposant:.3f}"
            )

        else:

            axe.set_title(titre)

            print(
                f"{titre} : donnees insuffisantes"
            )

        axe.set_xlabel("Taille n")
        axe.set_ylabel("Temps maximal (s)")

        axe.set_xscale("log")

        if all(t > 0 for t in maximums):
            axe.set_yscale("log")

        axe.grid(True, alpha=0.25)

        axe.legend()

    fig.suptitle(
        "Enveloppes superieures experimentales",
        fontsize=15
    )

    fig.tight_layout()

    chemin = (
        DOSSIER_GRAPHIQUES
        / "enveloppes_superieures.png"
    )

    fig.savefig(
        chemin, dpi=250, bbox_inches="tight"
    )

    plt.close(fig)


# ==================================================
# 6. Comparaison des deux méthodes
# ==================================================

def tracer_comparaison(resultats):

    mesures = [
        resultat
        for resultat in resultats
        if resultat["rapport"] is not None
    ]

    if not mesures:
        raise ValueError("Aucun rapport calculable.")

    x = [
        resultat["n"]
        for resultat in mesures
    ]

    y = [
        resultat["rapport"]
        for resultat in mesures
    ]

    tailles, maximums = calculer_maximums(
        mesures, "rapport"
    )

    fig, axe = plt.subplots(figsize=(10, 6))

    # Nuage de points des rapports
    axe.scatter(
        x, y,
        alpha=0.4,
        s=15,
        label="Rapports mesures"
    )

    # Rapport maximal pour chaque taille
    axe.plot(
        tailles,
        maximums,
        marker="o",
        label="Rapport maximal"
    )

    # Seuil d'égalité des deux méthodes
    axe.axhline(
        y=1,
        linestyle="--",
        label="Temps identiques"
    )

    axe.set_xscale("log")

    axe.set_xlabel("Taille n")

    axe.set_ylabel(
        "(theta_NO + t_NO) / (theta_BH + t_BH)"
    )

    axe.set_title(
        "Comparaison des performances globales"
    )

    axe.legend()

    axe.grid(True, alpha=0.25)

    fig.tight_layout()

    chemin = DOSSIER_GRAPHIQUES / "comparaison.png"

    fig.savefig(
        chemin, dpi=250, bbox_inches="tight"
    )

    plt.close(fig)


# ==================================================
# 7. Génération de tous les graphiques
# ==================================================

def generer_graphiques(chemin=FICHIER_RESULTATS):

    DOSSIER_GRAPHIQUES.mkdir(
        parents=True,
        exist_ok=True
    )

    resultats = lire_resultats(chemin)

    # Vérification du nombre d'essais disponibles
    compteurs = defaultdict(set)

    for resultat in resultats:

        compteurs[resultat["n"]].add(
            resultat["essai"]
        )

    print("\n===== REALISATIONS DISPONIBLES =====")

    for n in sorted(compteurs):

        nombre = len(compteurs[n])

        print(f"n = {n} : {nombre} essais")

        if nombre < 100:

            print(
                "Attention : echantillon incomplet."
            )

    tracer_nuages_points(resultats)

    tracer_enveloppes(resultats)

    tracer_comparaison(resultats)

    print("\nGraphiques enregistres dans :")

    print(DOSSIER_GRAPHIQUES)


if __name__ == "__main__":

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--fichier",
        type=Path,
        default=FICHIER_RESULTATS
    )

    args = parser.parse_args()

    generer_graphiques(args.fichier)
