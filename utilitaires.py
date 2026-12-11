
from pathlib import Path


# Dossier contenant les 24 problèmes
DOSSIER_PROBLEMES = Path(__file__).resolve().parent / "problemes"


# 1. Vérification des dimensions d'une matrice

def dimensions(M):
    n = len(M)

    if n == 0 or len(M[0]) == 0:
        raise ValueError("La matrice doit être non vide.")

    m = len(M[0])

    if any(len(ligne) != m for ligne in M):
        raise ValueError("La matrice doit être rectangulaire.")

    return n, m


# 2. Vérification de l'équilibre du problème

def verifier_equilibre(P, C):
    return (
        len(P) > 0
        and len(C) > 0
        and all(p >= 0 for p in P)
        and all(c >= 0 for c in C)
        and sum(P) == sum(C)
    )


# 3. Lecture et stockage des données

def lire_probleme(chemin):

    with open(chemin, "r", encoding="utf-8-sig") as fichier:
        lignes = [
            list(map(int, ligne.split()))
            for ligne in fichier
            if ligne.strip()
        ]

    if not lignes or len(lignes[0]) != 2:
        raise ValueError("Dimensions manquantes.")

    n, m = lignes[0]

    if n <= 0 or m <= 0:
        raise ValueError("Dimensions invalides.")

    if len(lignes) != n + 2:
        raise ValueError("Nombre de lignes incorrect.")

    A = []
    P = []

    for ligne in lignes[1:-1]:

        if len(ligne) != m + 1:
            raise ValueError("Nombre de valeurs incorrect.")

        A.append(ligne[:m])
        P.append(ligne[m])

    C = lignes[-1]

    if len(C) != m:
        raise ValueError("Nombre de commandes incorrect.")

    if any(a < 0 for ligne in A for a in ligne):
        raise ValueError("Coûts négatifs interdits.")

    if not verifier_equilibre(P, C):
        raise ValueError("Le problème est non équilibré ou contient des quantités négatives.")

    return A, P, C


# 4. Chargement d'un problème par son numéro

def charger_probleme(numero):

    if not isinstance(numero, int) or not 1 <= numero <= 24:
        raise ValueError("Choisir un problème entre 1 et 24.")

    chemin = DOSSIER_PROBLEMES / f"probleme{numero}.txt"

    return lire_probleme(chemin)


# 5. Calcul du coût total du transport

def cout_total(A, B):

    n, m = dimensions(A)

    if dimensions(B) != (n, m):
        raise ValueError("Matrices incompatibles.")

    cout = 0

    for i in range(n):
        for j in range(m):
            cout += A[i][j] * B[i][j]

    return cout


# 6. Vérification d'une proposition de transport

def verifier_proposition(B, P, C):

    n, m = dimensions(B)

    if len(P) != n or len(C) != m:
        return False

    # Vérification des quantités
    for ligne in B:
        for valeur in ligne:
            if valeur < 0:
                return False

    # Vérification des provisions
    for i in range(n):
        if sum(B[i]) != P[i]:
            return False

    # Vérification des commandes
    for j in range(m):
        if sum(B[i][j] for i in range(n)) != C[j]:
            return False

    return True


# 7. Fonction générale d'affichage des matrices

def afficher_matrice(M, titre="Matrice", P=None, C=None,
                     *, base=None, verbose=True):

    if not verbose:
        return

    n, m = dimensions(M)

    if P is not None and len(P) != n:
        raise ValueError("Nombre de provisions incorrect.")

    if C is not None and len(C) != m:
        raise ValueError("Nombre de commandes incorrect.")

    # Création de l'en-tête
    entete = [""]

    for j in range(m):
        entete.append(f"C{j + 1}")

    if P is not None:
        entete.append("Provisions")

    lignes = [entete]

    # Création des lignes du tableau
    for i in range(n):

        ligne = [f"P{i + 1}"]

        for j in range(m):

            valeur = M[i][j]

            if base is not None and valeur == 0:

                if (i, j) in base:
                    ligne.append("0*")
                else:
                    ligne.append("-")

            else:
                ligne.append(str(valeur))

        if P is not None:
            ligne.append(str(P[i]))

        lignes.append(ligne)

    # Ajout des commandes
    if C is not None:

        ligne = ["Commandes"]

        for commande in C:
            ligne.append(str(commande))

        if P is not None:
            ligne.append(str(sum(C)))

        lignes.append(ligne)

    # Calcul automatique de la largeur des colonnes
    largeurs = []

    for j in range(len(entete)):
        largeur = max(len(ligne[j]) for ligne in lignes)
        largeurs.append(largeur)

    separation = "+" + "+".join(
        "-" * (largeur + 2)
        for largeur in largeurs
    ) + "+"

    # Affichage du tableau
    print("\n" + titre)
    print(separation)

    for ligne in lignes:

        print(
            "|" + "|".join(
                f" {valeur:>{largeur}} "
                for valeur, largeur in zip(ligne, largeurs)
            ) + "|"
        )

        print(separation)

    if base is not None:
        print("0* : arête de base de quantité nulle")
        print("-  : case vide hors base")


# 8. Affichage de la matrice des coûts

def afficher_couts(A, P=None, C=None, verbose=True):

    afficher_matrice(
        A,
        "Matrice des coûts unitaires",
        P,
        C,
        verbose=verbose
    )


# 9. Affichage de la proposition de transport

def afficher_proposition(B, P=None, C=None,
                         base=None, verbose=True):

    afficher_matrice(
        B,
        "Proposition de transport",
        P,
        C,
        base=base,
        verbose=verbose
    )


# 10. Affichage des coûts potentiels

def afficher_couts_potentiels(M, verbose=True):

    afficher_matrice(
        M,
        "Table des coûts potentiels",
        verbose=verbose
    )


# 11. Affichage des coûts marginaux

def afficher_couts_marginaux(M, verbose=True):

    afficher_matrice(
        M,
        "Table des coûts marginaux",
        verbose=verbose
    )


# 12. Affichage des potentiels par sommet

def afficher_potentiels(u, v, verbose=True):

    if not verbose:
        return

    print("\nPotentiels des fournisseurs :")

    for i in range(len(u)):
        print(f"P{i + 1} = {u[i]}")

    print("\nPotentiels des clients :")

    for j in range(len(v)):
        print(f"C{j + 1} = {v[j]}")
