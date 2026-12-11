
import random
import csv
import argparse
import platform

from pathlib import Path
from time import process_time_ns

from initialisation import nord_ouest, balas_hammer
from marche_pied import marche_pied

from utilitaires import (
    cout_total,
    verifier_proposition
)


# ==================================================
# Configuration
# ==================================================

TAILLES = [10, 40, 100, 400, 1000, 4000, 10000]

NB_ESSAIS = 100

GRAINE = 42

DOSSIER_RESULTATS = (
    Path(__file__).resolve().parent / "resultats"
)

FICHIER_RESULTATS = DOSSIER_RESULTATS / "mesures.csv"

COLONNES = [
    "n",
    "essai",
    "theta_no",
    "theta_bh",
    "t_no",
    "t_bh",
    "total_no",
    "total_bh",
    "rapport"
]


# ==================================================
# 1. Génération d'un problème aléatoire équilibré
# ==================================================

def generer_probleme(n, rng=None):

    if n <= 0:
        raise ValueError("La taille doit etre positive.")

    if rng is None:
        rng = random

    # Matrice des coûts unitaires
    A = [
        [rng.randint(1, 100) for j in range(n)]
        for i in range(n)
    ]

    # Provisions et commandes
    P = [0] * n
    C = [0] * n

    # Génération de la matrice temporaire
    # sans la conserver entièrement en mémoire
    for i in range(n):

        for j in range(n):

            valeur = rng.randint(1, 100)

            P[i] += valeur
            C[j] += valeur

    return A, P, C


# ==================================================
# 2. Mesure des performances d'une méthode
# ==================================================

def mesurer_methode(A, P, C, methode):

    # Mesure du temps d'initialisation
    debut = process_time_ns()

    B, base = methode(A, P, C, verbose=False)

    fin = process_time_ns()

    theta = (fin - debut) / 1e9

    # Vérification de la proposition initiale
    if not verifier_proposition(B, P, C):

        raise RuntimeError(
            "Proposition initiale invalide."
        )

    # Mesure du temps d'optimisation
    debut = process_time_ns()

    B, base = marche_pied(
        A, B, base, verbose=False
    )

    fin = process_time_ns()

    t = (fin - debut) / 1e9

    # Vérification de la proposition finale
    if not verifier_proposition(B, P, C):

        raise RuntimeError(
            "Proposition finale invalide."
        )

    cout = cout_total(A, B)

    return theta, t, cout


# ==================================================
# 3. Comparaison des deux méthodes
# ==================================================

def mesurer_probleme(n, essai):

    # Graine indépendante pour chaque réalisation
    rng = random.Random(f"{GRAINE}-{n}-{essai}")

    A, P, C = generer_probleme(n, rng)

    # Alternance de l'ordre des méthodes
    # pour limiter les biais liés à l'exécution
    if essai % 2 == 0:

        theta_no, t_no, cout_no = mesurer_methode(
            A, P, C, nord_ouest
        )

        theta_bh, t_bh, cout_bh = mesurer_methode(
            A, P, C, balas_hammer
        )

    else:

        theta_bh, t_bh, cout_bh = mesurer_methode(
            A, P, C, balas_hammer
        )

        theta_no, t_no, cout_no = mesurer_methode(
            A, P, C, nord_ouest
        )

    # Les deux méthodes doivent atteindre
    # le même coût optimal
    if cout_no != cout_bh:

        raise RuntimeError(
            "Les couts finaux sont differents."
        )

    total_no = theta_no + t_no
    total_bh = theta_bh + t_bh

    rapport = (
        total_no / total_bh
        if total_bh > 0 else None
    )

    return {
        "n": n,
        "essai": essai,
        "theta_no": theta_no,
        "theta_bh": theta_bh,
        "t_no": t_no,
        "t_bh": t_bh,
        "total_no": total_no,
        "total_bh": total_bh,
        "rapport": rapport
    }


# ==================================================
# 4. Lecture des essais déjà réalisés
# ==================================================

def charger_essais_existants(chemin):

    essais = set()

    if not chemin.exists():
        return essais

    with chemin.open(
        "r", encoding="utf-8", newline=""
    ) as fichier:

        lecteur = csv.DictReader(fichier)

        if lecteur.fieldnames != COLONNES:

            raise ValueError(
                "Format du fichier CSV incompatible."
            )

        for ligne in lecteur:

            essais.add((
                int(ligne["n"]),
                int(ligne["essai"])
            ))

    return essais


# ==================================================
# 5. Étude expérimentale de complexité
# ==================================================

def mesurer_complexite(
    tailles=TAILLES,
    nb_essais=NB_ESSAIS,
    chemin=FICHIER_RESULTATS
):

    chemin = Path(chemin)

    chemin.parent.mkdir(
        parents=True, exist_ok=True
    )

    if nb_essais <= 0:
        raise ValueError("Nombre d'essais invalide.")

    if any(n <= 0 for n in tailles):
        raise ValueError("Taille invalide.")

    essais_existants = charger_essais_existants(
        chemin
    )

    nouveau_fichier = not chemin.exists()

    print("\n===== ETUDE DE COMPLEXITE =====")

    print("Systeme :", platform.system())
    print("Machine :", platform.machine())
    print("Processeur :", platform.processor())
    print("Python :", platform.python_version())

    print("Tailles :", tailles)
    print("Nombre d'essais par taille :", nb_essais)

    with chemin.open(
        "a", encoding="utf-8", newline=""
    ) as fichier:

        writer = csv.DictWriter(
            fichier,
            fieldnames=COLONNES
        )

        if nouveau_fichier:
            writer.writeheader()
            fichier.flush()

        for n in sorted(set(tailles)):

            print(f"\n===== TAILLE {n} x {n} =====")

            for essai in range(1, nb_essais + 1):

                # Ne pas recommencer un essai terminé
                if (n, essai) in essais_existants:
                    continue

                resultat = mesurer_probleme(n, essai)

                writer.writerow(resultat)

                # Enregistrement après chaque réalisation
                fichier.flush()

                essais_existants.add((n, essai))

                print(
                    f"n = {n:<6} "
                    f"Essai {essai:>3}/{nb_essais} | "
                    f"NO : {resultat['total_no']:.6f} s | "
                    f"BH : {resultat['total_bh']:.6f} s",
                    flush=True
                )

    print("\nMesures enregistrees dans :")
    print(chemin)


# ==================================================
# 6. Lancement du programme
# ==================================================

if __name__ == "__main__":

    parser = argparse.ArgumentParser(
        description="Etude de complexite"
    )

    parser.add_argument(
        "--tailles",
        nargs="+",
        type=int,
        default=TAILLES
    )

    parser.add_argument(
        "--essais",
        type=int,
        default=NB_ESSAIS
    )

    parser.add_argument(
        "--sortie",
        type=Path,
        default=FICHIER_RESULTATS
    )

    args = parser.parse_args()

    try:

        mesurer_complexite(
            args.tailles,
            args.essais,
            args.sortie
        )

    except KeyboardInterrupt:

        print("\nExperience interrompue.")

        print(
            "Les essais termines ont ete enregistres."
        )
