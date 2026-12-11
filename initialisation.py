
from utilitaires import (
    dimensions,
    verifier_equilibre,
    afficher_proposition,
    cout_total
)


# ==================================================
# 1. Vérification des données
# ==================================================

def verifier_donnees(A, P, C):

    n, m = dimensions(A)

    if len(P) != n or len(C) != m:
        raise ValueError("Dimensions incompatibles.")

    if not verifier_equilibre(P, C):
        raise ValueError("Le problème doit être équilibré.")

    return n, m


# ==================================================
# 2. Algorithme Nord-Ouest
# ==================================================

def nord_ouest(A, P, C, verbose=True):

    n, m = verifier_donnees(A, P, C)

    # Copies pour ne pas modifier les données originales
    provisions = list(P)
    commandes = list(C)

    # Matrice des quantités transportées
    B = [[0 for j in range(m)] for i in range(n)]

    # Ensemble des arêtes de base
    base = set()

    i = 0
    j = 0
    iteration = 0

    if verbose:
        print("\n===== ALGORITHME NORD-OUEST =====")

    while i < n and j < m:

        # Ignorer les provisions épuisées
        if provisions[i] == 0:
            i += 1
            continue

        # Ignorer les commandes satisfaites
        if commandes[j] == 0:
            j += 1
            continue

        iteration += 1

        # Quantité maximale transportable
        quantite = min(provisions[i], commandes[j])

        B[i][j] = quantite

        base.add((i, j))

        # Mise à jour des quantités restantes
        provisions[i] -= quantite
        commandes[j] -= quantite

        if verbose:
            print(f"\nIteration {iteration}")
            print(f"Arete choisie : P{i+1} - C{j+1}")
            print(f"Quantite transportee : {quantite}")
            print("Provisions restantes :", provisions)
            print("Commandes restantes :", commandes)

            afficher_proposition(
                B, provisions, commandes, base
            )

        # Passage à la ligne suivante
        if provisions[i] == 0:
            i += 1

        # Passage à la colonne suivante
        if commandes[j] == 0:
            j += 1

    if verbose:
        print("\nProposition initiale Nord-Ouest :")

        afficher_proposition(B, P, C, base)

        print("Cout total :", cout_total(A, B))

    return B, base


# ==================================================
# 3. Calcul d'une pénalité
# ==================================================

def calculer_penalite(couts):

    if len(couts) == 0:
        return None

    # Une seule case disponible : choix imposé
    if len(couts) == 1:
        return float("inf")

    # Recherche des deux plus petits coûts
    minimum1 = float("inf")
    minimum2 = float("inf")

    for cout in couts:

        if cout < minimum1:
            minimum2 = minimum1
            minimum1 = cout

        elif cout < minimum2:
            minimum2 = cout

    return minimum2 - minimum1


# ==================================================
# 4. Calcul des pénalités des lignes et colonnes
# ==================================================

def calculer_penalites(A, provisions, commandes):

    n = len(A)
    m = len(A[0])

    penalites_lignes = {}
    penalites_colonnes = {}

    # Pénalités des lignes
    for i in range(n):

        if provisions[i] > 0:

            couts = [
                A[i][j]
                for j in range(m)
                if commandes[j] > 0
            ]

            if couts:
                penalites_lignes[i] = calculer_penalite(couts)

    # Pénalités des colonnes
    for j in range(m):

        if commandes[j] > 0:

            couts = [
                A[i][j]
                for i in range(n)
                if provisions[i] > 0
            ]

            if couts:
                penalites_colonnes[j] = calculer_penalite(couts)

    return penalites_lignes, penalites_colonnes


# ==================================================
# 5. Affichage des pénalités
# ==================================================

def afficher_penalites(penalites_lignes,
                        penalites_colonnes):

    print("\nPenalites des lignes :")

    for i, penalite in penalites_lignes.items():
        print(f"P{i+1} : {penalite}")

    print("\nPenalites des colonnes :")

    for j, penalite in penalites_colonnes.items():
        print(f"C{j+1} : {penalite}")


# ==================================================
# 6. Recherche de la pénalité maximale
# ==================================================

def penalite_maximale(penalites_lignes,
                      penalites_colonnes):

    maximum = max(
        list(penalites_lignes.values())
        + list(penalites_colonnes.values())
    )

    lignes_max = [
        i for i, penalite in penalites_lignes.items()
        if penalite == maximum
    ]

    colonnes_max = [
        j for j, penalite in penalites_colonnes.items()
        if penalite == maximum
    ]

    return maximum, lignes_max, colonnes_max


# ==================================================
# 7. Choix de la meilleure arête
# ==================================================

def choisir_arete(A, provisions, commandes,
                  lignes_max, colonnes_max):

    n = len(A)
    m = len(A[0])

    candidates = set()

    # Cases disponibles des lignes de pénalité maximale
    for i in lignes_max:

        for j in range(m):

            if commandes[j] > 0:
                candidates.add((i, j))

    # Cases disponibles des colonnes de pénalité maximale
    for j in colonnes_max:

        for i in range(n):

            if provisions[i] > 0:
                candidates.add((i, j))

    # Critères de sélection :
    # 1. Coût unitaire minimal
    # 2. Quantité transportable maximale
    # 3. Plus petits indices en cas d'égalité

    i, j = min(
        candidates,
        key=lambda case: (
            A[case[0]][case[1]],
            -min(
                provisions[case[0]],
                commandes[case[1]]
            ),
            case[0],
            case[1]
        )
    )

    return i, j


# ==================================================
# 8. Algorithme Balas-Hammer
# ==================================================

def balas_hammer(A, P, C, verbose=True):

    n, m = verifier_donnees(A, P, C)

    provisions = list(P)
    commandes = list(C)

    B = [[0 for j in range(m)] for i in range(n)]

    base = set()

    iteration = 0

    if verbose:
        print("\n===== ALGORITHME BALAS-HAMMER =====")

    while any(p > 0 for p in provisions):

        iteration += 1

        # Calcul des pénalités
        penalites_lignes, penalites_colonnes = (
            calculer_penalites(
                A, provisions, commandes
            )
        )

        # Recherche des pénalités maximales
        maximum, lignes_max, colonnes_max = (
            penalite_maximale(
                penalites_lignes,
                penalites_colonnes
            )
        )

        if verbose:

            print(f"\n===== ITERATION {iteration} =====")

            afficher_penalites(
                penalites_lignes,
                penalites_colonnes
            )

            print("\nPenalite maximale :", maximum)

            print(
                "Lignes de penalite maximale :",
                [f"P{i+1}" for i in lignes_max]
            )

            print(
                "Colonnes de penalite maximale :",
                [f"C{j+1}" for j in colonnes_max]
            )

        # Choix de l'arête
        i, j = choisir_arete(
            A,
            provisions,
            commandes,
            lignes_max,
            colonnes_max
        )

        # Calcul de la quantité à transporter
        quantite = min(provisions[i], commandes[j])

        B[i][j] = quantite

        base.add((i, j))

        # Mise à jour des quantités restantes
        provisions[i] -= quantite
        commandes[j] -= quantite

        if verbose:

            print(f"\nArete choisie : P{i+1} - C{j+1}")

            print("Cout unitaire :", A[i][j])

            print("Quantite transportee :", quantite)

            print("Provisions restantes :", provisions)

            print("Commandes restantes :", commandes)

            afficher_proposition(
                B, provisions, commandes, base
            )

    if verbose:

        print("\nProposition initiale Balas-Hammer :")

        afficher_proposition(B, P, C, base)

        print("Cout total :", cout_total(A, B))

    return B, base
