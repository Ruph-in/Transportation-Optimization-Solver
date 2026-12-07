
import argparse
import csv
from pathlib import Path
from time import process_time
import numpy as np

TAILLES = [10, 40, 100, 400, 1000, 4000, 10000]

DOSSIER = Path(__file__).resolve().parent / "resultats"

CHAMPS = [
    "n", "essai", "theta_no", "theta_bh",
    "t_no", "t_bh", "total_no", "total_bh", "rapport"
]


# Génération d'un problème de transport équilibré
def generer_probleme(n, rng):

    couts = rng.integers(
        1, 101, size=(n, n), dtype=np.uint8
    )

    temp = rng.integers(
        1, 101, size=(n, n), dtype=np.uint8
    )

    provisions = temp.sum(axis=1, dtype=np.int64)
    commandes = temp.sum(axis=0, dtype=np.int64)

    return couts, provisions, commandes


# Mesure du temps CPU d'une fonction
def mesurer(fonction, *args):

    debut = process_time()

    resultat = fonction(*args)

    duree = process_time() - debut

    return resultat, duree


# Comparaison des deux méthodes
def mesurer_probleme(couts, provisions, commandes,
                     no, bh, optimiser):

    def donnees():
        return (
            couts.copy(),
            provisions.copy(),
            commandes.copy()
        )

    # Initialisation Nord-Ouest
    a, p, c = donnees()

    proposition_no, theta_no = mesurer(no, a, p, c)

    # Marche-pied après Nord-Ouest
    a, p, c = donnees()

    _, t_no = mesurer(
        optimiser, a, p, c, proposition_no
    )

    del proposition_no

    # Initialisation Balas-Hammer
    a, p, c = donnees()

    proposition_bh, theta_bh = mesurer(bh, a, p, c)

    # Marche-pied après Balas-Hammer
    a, p, c = donnees()

    _, t_bh = mesurer(
        optimiser, a, p, c, proposition_bh
    )

    # Calcul des temps totaux
    total_no = theta_no + t_no
    total_bh = theta_bh + t_bh

    # Comparaison des deux méthodes
    if total_bh != 0:
        rapport = total_no / total_bh
    else:
        rapport = float("nan")

    return [
        theta_no, theta_bh,
        t_no, t_bh,
        total_no, total_bh,
        rapport
    ]


# Réalisation de l'étude de complexité
def lancer_etude(no, bh, optimiser,
                 tailles=TAILLES, essais=100,
                 graine=42, fichier="mesures.csv"):

    DOSSIER.mkdir(exist_ok=True)

    chemin = DOSSIER / fichier

    with chemin.open(
        "a+", newline="", encoding="utf-8"
    ) as f:

        f.seek(0)

        # Récupération des essais déjà réalisés
        faits = {
            (int(r["n"]), int(r["essai"]))
            for r in csv.DictReader(f)
        }

        f.seek(0, 2)

        writer = csv.writer(f)

        if f.tell() == 0:
            writer.writerow(CHAMPS)

        # Parcours des différentes tailles
        for n in tailles:

            for i in range(1, essais + 1):

                if (n, i) in faits:
                    continue

                rng = np.random.default_rng(
                    np.random.SeedSequence([graine, n, i])
                )

                donnees = generer_probleme(n, rng)

                valeurs = mesurer_probleme(
                    *donnees, no, bh, optimiser
                )

                writer.writerow([n, i, *valeurs])

                f.flush()

                print(
                    f"Taille {n} : essai {i}/{essais}",
                    flush=True
                )

    return chemin


# Programme principal
if __name__ == "__main__":

    parser = argparse.ArgumentParser()

    parser.add_argument("--test", action="store_true")

    args = parser.parse_args()

    # Importation des fonctions des coéquipiers
    from initialisation import nord_ouest, balas_hammer
    from marche_pied import marche_pied

    lancer_etude(
        nord_ouest,
        balas_hammer,
        marche_pied,
        tailles=[10] if args.test else TAILLES,
        essais=3 if args.test else 100,
        fichier="test.csv" if args.test else "mesures.csv"
    )
