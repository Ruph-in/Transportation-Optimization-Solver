
import argparse
import csv
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

RACINE = Path(__file__).resolve().parent

SERIES = {
    "theta_no": "Initialisation Nord-Ouest",
    "theta_bh": "Initialisation Balas-Hammer",
    "t_no": "Marche-pied après Nord-Ouest",
    "t_bh": "Marche-pied après Balas-Hammer",
    "total_no": "Temps total Nord-Ouest",
    "total_bh": "Temps total Balas-Hammer",
    "rapport": "Rapport NO / BH"
}


# Création des graphiques
def tracer(fichier):

    # Lecture des résultats
    with open(fichier, encoding="utf-8") as f:
        lignes = list(csv.DictReader(f))

    if not lignes:
        raise ValueError("Aucune mesure disponible")

    dossier = RACINE / "graphiques"
    dossier.mkdir(exist_ok=True)

    n = np.array([int(r["n"]) for r in lignes])

    tailles = np.unique(n)

    # Sauvegarde des valeurs maximales
    with (dossier / "maxima.csv").open(
        "w", newline="", encoding="utf-8"
    ) as f:

        writer = csv.writer(f)

        writer.writerow([
            "serie", "n", "nombre_essais", "maximum"
        ])

        # Création des sept graphiques
        for cle, titre in SERIES.items():

            y = np.array([
                float(r[cle]) for r in lignes
            ])

            # Calcul du maximum pour chaque taille
            maxima = [
                np.nanmax(y[n == k])
                for k in tailles
            ]

            for k, maximum in zip(tailles, maxima):

                writer.writerow([
                    cle,
                    k,
                    int(np.sum(n == k)),
                    maximum
                ])

            # Création de la figure
            fig, ax = plt.subplots(figsize=(8, 5))

            # Nuage de points
            ax.scatter(
                n, y,
                s=12,
                alpha=0.35,
                label="Mesures CPU"
            )

            # Courbe des maxima
            ax.plot(
                tailles,
                maxima,
                "o-",
                label="Maximum observé"
            )

            # Échelle logarithmique
            ax.set_xscale("log")

            if np.all(y[np.isfinite(y)] > 0):
                ax.set_yscale("log")

            # Comparaison Nord-Ouest / Balas-Hammer
            if cle == "rapport":

                ax.axhline(
                    1,
                    linestyle="--",
                    label="Temps égaux"
                )

            ax.set(
                xlabel="Taille n",
                ylabel="Rapport sans unité"
                if cle == "rapport"
                else "Temps CPU (s)",
                title=titre
            )

            ax.grid(alpha=0.2)
            ax.legend()

            fig.tight_layout()

            # Sauvegarde du graphique
            fig.savefig(
                dossier / f"{cle}.png",
                dpi=180
            )

            plt.close(fig)

            # Estimation de la complexité
            if (
                cle != "rapport"
                and len(tailles) > 1
                and np.all(np.array(maxima) > 0)
            ):

                pente = np.polyfit(
                    np.log(tailles),
                    np.log(maxima),
                    1
                )[0]

                print(
                    f"{cle} : exposant empirique "
                    f"{pente:.2f}"
                )


# Programme principal
if __name__ == "__main__":

    parser = argparse.ArgumentParser()

    parser.add_argument("--test", action="store_true")

    args = parser.parse_args()

    tracer(
        RACINE / "resultats" /
        ("test.csv" if args.test else "mesures.csv")
    )
