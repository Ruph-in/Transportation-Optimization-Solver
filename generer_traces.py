
from pathlib import Path
from contextlib import redirect_stdout
import argparse

from main import resoudre_probleme


# Dossier des traces d'exécution
DOSSIER_TRACES = Path(__file__).resolve().parent / "traces"


# ==================================================
# 1. Génération d'une trace d'exécution
# ==================================================

def generer_trace(numero, methode, groupe, equipe):

    # Création du dossier s'il n'existe pas
    DOSSIER_TRACES.mkdir(exist_ok=True)

    # Respect du format demandé dans le sujet
    nom_fichier = (
        f"{groupe}-{equipe}-trace{numero}-{methode}.txt"
    )

    chemin = DOSSIER_TRACES / nom_fichier

    # Fichier temporaire pour éviter les traces incomplètes
    temporaire = chemin.with_suffix(".tmp")

    try:

        with temporaire.open("w", encoding="utf-8") as fichier:

            # Redirection des affichages vers le fichier
            with redirect_stdout(fichier):

                print("EFREI PARIS")
                print("PROJET DE RECHERCHE OPERATIONNELLE")
                print("Annee universitaire 2026-2027")
                print("Groupe :", groupe)
                print("Equipe :", equipe)
                print("Probleme :", numero)

                print(
                    "Methode :",
                    "Nord-Ouest" if methode == "no"
                    else "Balas-Hammer"
                )

                # Exécution complète avec affichages
                resoudre_probleme(
                    numero,
                    methode,
                    verbose=True
                )

        # Enregistrement de la trace terminée
        temporaire.replace(chemin)

    finally:

        if temporaire.exists():
            temporaire.unlink()

    print(f"Trace generee : {nom_fichier}")

    return chemin


# ==================================================
# 2. Génération des 48 traces
# ==================================================

def generer_traces(groupe, equipe):

    compteur = 0

    print("\n===== GENERATION DES TRACES =====\n")

    for numero in range(1, 25):

        for methode in ("no", "bh"):

            generer_trace(
                numero,
                methode,
                groupe,
                equipe
            )

            compteur += 1

    print("\n========================================")
    print("Nombre de traces generees :", compteur)
    print("Dossier :", DOSSIER_TRACES)
    print("========================================")


# ==================================================
# 3. Lancement du script
# ==================================================

if __name__ == "__main__":

    parser = argparse.ArgumentParser(
        description="Generation des 48 traces d'execution"
    )

    parser.add_argument("groupe", type=int, nargs="?", default=3)
    parser.add_argument("equipe", type=int, nargs="?", default=2)

    args = parser.parse_args()

    if args.groupe <= 0 or args.equipe <= 0:
        parser.error("Les numeros doivent etre positifs.")

    generer_traces(args.groupe, args.equipe)
