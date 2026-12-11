
from utilitaires import (
    charger_probleme,
    afficher_couts,
    cout_total,
    verifier_proposition
)

from initialisation import (
    nord_ouest,
    balas_hammer
)

from marche_pied import marche_pied


# ==================================================
# 1. Résolution complète d'un problème
# ==================================================

def resoudre_probleme(numero, methode, verbose=True):

    # Chargement des données
    A, P, C = charger_probleme(numero)

    if verbose:

        print("\n========================================")
        print(f" PROBLEME DE TRANSPORT N° {numero}")
        print("========================================")

        afficher_couts(A, P, C)

    # Choix de la méthode d'initialisation
    if methode == "no":

        B, base = nord_ouest(A, P, C, verbose)

    elif methode == "bh":

        B, base = balas_hammer(A, P, C, verbose)

    else:

        raise ValueError("Methode inconnue.")

    # Vérification de la proposition initiale
    if not verifier_proposition(B, P, C):

        raise ValueError(
            "La proposition initiale est invalide."
        )

    cout_initial = cout_total(A, B)

    # Optimisation par la méthode du marche-pied
    B, base = marche_pied(A, B, base, verbose)

    # Vérification de la proposition finale
    if not verifier_proposition(B, P, C):

        raise ValueError(
            "La proposition finale est invalide."
        )

    cout_final = cout_total(A, B)

    if cout_final > cout_initial:
        raise RuntimeError("Le cout a augmente.")

    # Calcul des économies réalisées
    economie = cout_initial - cout_final

    pourcentage = (
        economie / cout_initial * 100
        if cout_initial != 0 else 0
    )

    if verbose:

        print("\n========================================")
        print(" RESUME DE LA RESOLUTION")
        print("========================================")

        print("Probleme :", numero)

        print(
            "Methode :",
            "Nord-Ouest" if methode == "no"
            else "Balas-Hammer"
        )

        print("Cout initial :", cout_initial)
        print("Cout optimal :", cout_final)
        print("Economie :", economie)
        print(f"Reduction du cout : {pourcentage:.2f} %")

    return B, base


# ==================================================
# 2. Affichage du menu principal
# ==================================================

def afficher_menu():

    print("\n========================================")
    print("      RECHERCHE OPERATIONNELLE")
    print("       PROBLEME DE TRANSPORT")
    print("========================================")

    print("1 - Resoudre un probleme de transport")
    print("0 - Quitter")


# ==================================================
# 3. Sélection du problème
# ==================================================

def choisir_probleme():

    while True:

        try:

            numero = int(
                input("Numero du probleme (1-24) : ")
            )

            if 1 <= numero <= 24:
                return numero

            print("Veuillez choisir un nombre entre 1 et 24.")

        except ValueError:

            print("Veuillez saisir un entier valide.")


# ==================================================
# 4. Sélection de la méthode d'initialisation
# ==================================================

def choisir_methode():

    while True:

        print("\nMethodes d'initialisation :")
        print("1 - Nord-Ouest")
        print("2 - Balas-Hammer")

        choix = input("Votre choix : ").strip()

        if choix == "1":
            return "no"

        elif choix == "2":
            return "bh"

        else:
            print("Choix invalide.")


# ==================================================
# 5. Programme principal
# ==================================================

def main():

    while True:

        afficher_menu()

        choix = input("Votre choix : ").strip()

        if choix == "0":

            print("\nFin du programme.")
            break

        elif choix == "1":

            numero = choisir_probleme()
            methode = choisir_methode()

            try:

                resoudre_probleme(numero, methode)

            except (OSError, ValueError, RuntimeError) as erreur:

                print("Erreur :", erreur)

        else:

            print("Choix invalide.")


# Lancement du programme principal
if __name__ == "__main__":
    main()
