
from utilitaires import (
    dimensions,
    cout_total,
    afficher_proposition,
    afficher_potentiels,
    afficher_couts_potentiels,
    afficher_couts_marginaux
)

from graphe_BFS import (
    construire_graphe,
    bfs,
    detecter_cycle,
    est_connexe,
    rendre_connexe
)


# ==================================================
# 1. Maximisation du transport sur un cycle
# ==================================================

def maximiser_cycle(A, B, base, cycle,
                    arete_entrante=None, verbose=True):

    cycle = list(cycle)

    if arete_entrante is not None:

        # Commencer le cycle par l'arête améliorante
        position = cycle.index(arete_entrante)

        cycle = cycle[position:] + cycle[:position]

    else:

        # Choisir le sens qui ne fait pas augmenter
        # le coût total du transport
        variation = sum(
            A[i][j] if k % 2 == 0 else -A[i][j]
            for k, (i, j) in enumerate(cycle)
        )

        if variation > 0:
            cycle = cycle[1:] + cycle[:1]

    # Alternance des signes + et -
    aretes_plus = cycle[::2]
    aretes_moins = cycle[1::2]

    # Calcul de la quantité maximale déplaçable
    delta = min(B[i][j] for i, j in aretes_moins)

    if verbose:

        print("\n===== MAXIMISATION SUR LE CYCLE =====")

        print("\nConditions sur les cases du cycle :")

        for k, (i, j) in enumerate(cycle):

            if k % 2 == 0:

                print(
                    f"P{i+1}-C{j+1} : "
                    f"{B[i][j]} + delta >= 0"
                )

            else:

                print(
                    f"P{i+1}-C{j+1} : "
                    f"{B[i][j]} - delta >= 0"
                )

        print("\ndelta >= 0")
        print("Delta maximal :", delta)

    # Recherche des arêtes pouvant sortir de la base
    sortantes = [
        (i, j)
        for i, j in aretes_moins
        if B[i][j] == delta
    ]

    # Addition de delta sur les cases positives
    for i, j in aretes_plus:
        B[i][j] += delta

    # Soustraction de delta sur les cases négatives
    for i, j in aretes_moins:
        B[i][j] -= delta

    if arete_entrante is not None:

        # Pendant un pivot, supprimer une seule arête
        # afin de conserver une base de n+m-1 arêtes
        sortantes = [min(sortantes)]

    # Suppression des arêtes sortantes
    for i, j in sortantes:

        base.remove((i, j))

        if verbose:

            print(
                f"Arete supprimee : P{i+1} - C{j+1}"
            )

    if delta == 0 and verbose:
        print("Pivot degenere : delta = 0")

    return B, base, delta


# ==================================================
# 2. Correction de la proposition de transport
# ==================================================

def corriger_base(A, B, base, verbose=True):

    n = len(A)
    m = len(A[0])

    # Supprimer les cycles éventuels
    while True:

        cycle = detecter_cycle(base, n, m, verbose)

        if cycle is None:
            break

        B, base, _ = maximiser_cycle(
            A, B, base, cycle,
            verbose=verbose
        )

    # Vérifier la connexité du graphe
    if not est_connexe(base, n, m, verbose):

        # Ajouter des arêtes de quantité nulle
        base = rendre_connexe(A, base, verbose)

    return B, base


# ==================================================
# 3. Calcul des potentiels par sommet
# ==================================================

def calculer_potentiels(A, base, verbose=True):

    n = len(A)
    m = len(A[0])

    u = [None] * n
    v = [None] * m

    graphe = construire_graphe(base, n, m)

    # Fixer arbitrairement le potentiel de P1 à zéro
    u[0] = 0

    # Parcours en largeur du graphe
    ordre, parents = bfs(graphe, "P1")

    if len(ordre) != n + m:
        raise ValueError("Le graphe doit etre connexe.")

    # Calcul des potentiels à partir des parents
    for sommet in ordre:

        parent = parents[sommet]

        if parent is None:
            continue

        if sommet.startswith("P"):

            i = int(sommet[1:]) - 1
            j = int(parent[1:]) - 1

            u[i] = A[i][j] - v[j]

        else:

            j = int(sommet[1:]) - 1
            i = int(parent[1:]) - 1

            v[j] = A[i][j] - u[i]

    afficher_potentiels(u, v, verbose=verbose)

    return u, v


# ==================================================
# 4. Calcul des coûts potentiels
# ==================================================

def couts_potentiels(u, v):

    n = len(u)
    m = len(v)

    M = [[0 for j in range(m)] for i in range(n)]

    for i in range(n):

        for j in range(m):

            M[i][j] = u[i] + v[j]

    return M


# ==================================================
# 5. Calcul des coûts marginaux
# ==================================================

def couts_marginaux(A, u, v):

    n = len(A)
    m = len(A[0])

    M = [[0 for j in range(m)] for i in range(n)]

    for i in range(n):

        for j in range(m):

            M[i][j] = A[i][j] - (u[i] + v[j])

    return M


# ==================================================
# 6. Recherche de la meilleure arête améliorante
# ==================================================

def meilleure_arete(M, base):

    n = len(M)
    m = len(M[0])

    minimum = 0
    arete = None

    for i in range(n):

        for j in range(m):

            if (i, j) not in base:

                if M[i][j] < minimum:

                    minimum = M[i][j]
                    arete = (i, j)

    return arete


# ==================================================
# 7. Règle de Bland
# ==================================================

def arete_bland(M, base):

    # Choisir la première arête améliorante
    # dans l'ordre des indices

    for i in range(len(M)):

        for j in range(len(M[0])):

            if (i, j) not in base and M[i][j] < 0:

                return i, j

    return None


# ==================================================
# 8. Méthode du marche-pied avec potentiel
# ==================================================

def marche_pied(A, B, base, verbose=True):

    n, m = dimensions(A)

    if dimensions(B) != (n, m):
        raise ValueError("Matrices incompatibles.")

    # Copies pour préserver les données initiales
    B = [list(ligne) for ligne in B]
    base = set(base)

    iteration = 0

    # Activation de Bland en cas de pivot dégénéré
    utiliser_bland = False

    # Provisions et commandes de la proposition initiale
    if verbose:

        P = [sum(ligne) for ligne in B]

        C = [
            sum(B[i][j] for i in range(n))
            for j in range(m)
        ]

        print("\n========================================")
        print(" METHODE DU MARCHE-PIED AVEC POTENTIEL")
        print("========================================")

    while True:

        iteration += 1

        # ------------------------------------------
        # Étape 1 : Affichage de la proposition
        # ------------------------------------------

        if verbose:

            print(f"\n===== ITERATION {iteration} =====")

            afficher_proposition(B, P, C, base)

            print("Cout total :", cout_total(A, B))

            print("\nVerification du graphe :")

        # ------------------------------------------
        # Étape 2 : Correction du graphe
        # ------------------------------------------

        ancienne_base = set(base) if verbose else None

        B, base = corriger_base(
            A, B, base, verbose
        )

        if verbose:

            print("Nombre d'aretes :", len(base))
            print("Nombre attendu :", n + m - 1)

            if base != ancienne_base:

                afficher_proposition(B, P, C, base)

                print(
                    "Cout apres correction :",
                    cout_total(A, B)
                )

        # Vérifier que la base possède la bonne taille
        if len(base) != n + m - 1:

            raise ValueError(
                "La base ne forme pas un arbre."
            )

        # ------------------------------------------
        # Étape 3 : Calcul des potentiels
        # ------------------------------------------

        u, v = calculer_potentiels(
            A, base, verbose
        )

        # ------------------------------------------
        # Étape 4 : Calcul des coûts potentiels
        # ------------------------------------------

        if verbose:

            potentiels = couts_potentiels(u, v)

            afficher_couts_potentiels(potentiels)

        # ------------------------------------------
        # Étape 5 : Calcul des coûts marginaux
        # ------------------------------------------

        marginaux = couts_marginaux(A, u, v)

        if verbose:

            afficher_couts_marginaux(marginaux)

        # ------------------------------------------
        # Étape 6 : Recherche d'une arête améliorante
        # ------------------------------------------

        arete = meilleure_arete(marginaux, base)

        # Absence d'arête améliorante : optimum atteint
        if arete is None:

            if verbose:

                print("\n================================")
                print(" SOLUTION OPTIMALE ATTEINTE")
                print("================================")

                afficher_proposition(B, P, C, base)

                print("Cout optimal :", cout_total(A, B))

                print("Nombre d'iterations :", iteration)

            return B, base

        if verbose:

            i, j = arete

            print(
                f"Meilleure arete ameliorante : "
                f"P{i+1} - C{j+1}"
            )

            print("Cout marginal :", marginaux[i][j])

        # Utiliser Bland après un pivot dégénéré
        # pour éviter le cyclage algorithmique
        if utiliser_bland:

            arete = arete_bland(marginaux, base)

            if verbose:

                i, j = arete

                print(
                    f"Arete retenue par Bland : "
                    f"P{i+1} - C{j+1}"
                )

        # ------------------------------------------
        # Étape 7 : Ajout de l'arête améliorante
        # ------------------------------------------

        base.add(arete)

        if verbose:

            i, j = arete

            print(f"Ajout de l'arete P{i+1} - C{j+1}")

        # ------------------------------------------
        # Étape 8 : Détection du cycle créé
        # ------------------------------------------

        cycle = detecter_cycle(base, n, m, verbose)

        if cycle is None:

            raise RuntimeError(
                "Aucun cycle apres ajout de l'arete."
            )

        # ------------------------------------------
        # Étape 9 : Maximisation sur le cycle
        # ------------------------------------------

        B, base, delta = maximiser_cycle(
            A,
            B,
            base,
            cycle,
            arete_entrante=arete,
            verbose=verbose
        )

        if delta == 0:

            utiliser_bland = True

            if verbose:

                print(
                    "Activation de la regle de Bland "
                    "pour eviter le cyclage."
                )
