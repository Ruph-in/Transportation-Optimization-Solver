
from collections import deque


# ==================================================
# 1. Construction du graphe biparti
# ==================================================

def construire_graphe(base, n, m):

    graphe = {}

    # Création des sommets fournisseurs
    for i in range(n):
        graphe[f"P{i+1}"] = []

    # Création des sommets clients
    for j in range(m):
        graphe[f"C{j+1}"] = []

    # Ajout des arêtes dans les deux sens
    for i, j in sorted(base):

        fournisseur = f"P{i+1}"
        client = f"C{j+1}"

        graphe[fournisseur].append(client)
        graphe[client].append(fournisseur)

    return graphe


# ==================================================
# 2. Parcours en largeur (BFS)
# ==================================================

def bfs(graphe, sommet_depart):

    visites = {sommet_depart}
    parents = {sommet_depart: None}

    file = deque([sommet_depart])
    ordre = []

    while file:

        sommet = file.popleft()
        ordre.append(sommet)

        for voisin in graphe[sommet]:

            if voisin not in visites:

                visites.add(voisin)
                parents[voisin] = sommet
                file.append(voisin)

    return ordre, parents


# ==================================================
# 3. Reconstruction d'un cycle
# ==================================================

def reconstruire_cycle(u, v, parents):

    chemin_u = []
    sommet = u

    # Remonter depuis u jusqu'à la racine
    while sommet is not None:

        chemin_u.append(sommet)
        sommet = parents[sommet]

    ancetres = set(chemin_u)

    chemin_v = []
    sommet = v

    # Remonter depuis v jusqu'à l'ancêtre commun
    while sommet not in ancetres:

        chemin_v.append(sommet)
        sommet = parents[sommet]

    ancetre_commun = sommet

    # Construction du cycle fermé
    cycle = (
        chemin_u[:chemin_u.index(ancetre_commun) + 1]
        + chemin_v[::-1]
        + [u]
    )

    return cycle


# ==================================================
# 4. Conversion d'un cycle en arêtes matricielles
# ==================================================

def cycle_vers_aretes(cycle):

    aretes = []

    for k in range(len(cycle) - 1):

        u = cycle[k]
        v = cycle[k + 1]

        if u.startswith("P"):

            i = int(u[1:]) - 1
            j = int(v[1:]) - 1

        else:

            i = int(v[1:]) - 1
            j = int(u[1:]) - 1

        aretes.append((i, j))

    return aretes


# ==================================================
# 5. Détection d'un cycle avec BFS
# ==================================================

def detecter_cycle(base, n, m, verbose=True):

    graphe = construire_graphe(base, n, m)

    visites = set()

    # Parcourir toutes les composantes du graphe
    for depart in graphe:

        if depart in visites:
            continue

        file = deque([depart])

        visites.add(depart)
        parents = {depart: None}

        while file:

            sommet = file.popleft()

            for voisin in graphe[sommet]:

                if voisin not in visites:

                    visites.add(voisin)
                    parents[voisin] = sommet
                    file.append(voisin)

                # Un voisin déjà visité qui n'est pas
                # le parent indique la présence d'un cycle
                elif voisin != parents[sommet]:

                    cycle = reconstruire_cycle(
                        sommet, voisin, parents
                    )

                    if verbose:

                        print("Le graphe est cyclique.")
                        print("Cycle detecte :")
                        print(" -> ".join(cycle))

                    return cycle_vers_aretes(cycle)

    if verbose:
        print("Le graphe est acyclique.")

    return None


# ==================================================
# 6. Recherche des composantes connexes
# ==================================================

def composantes_connexes(base, n, m, verbose=True):

    graphe = construire_graphe(base, n, m)

    visites = set()
    composantes = []

    for sommet in graphe:

        if sommet not in visites:

            ordre, _ = bfs(graphe, sommet)

            composantes.append(ordre)
            visites.update(ordre)

    if verbose:

        print(
            "Nombre de composantes connexes :",
            len(composantes)
        )

        for i, composante in enumerate(composantes):

            print(
                f"Composante {i+1} :",
                ", ".join(composante)
            )

    return composantes


# ==================================================
# 7. Test de connexité
# ==================================================

def est_connexe(base, n, m, verbose=True):

    composantes = composantes_connexes(
        base, n, m, verbose=False
    )

    connexe = len(composantes) == 1

    if verbose:

        if connexe:

            print("Le graphe est connexe.")

        else:

            print("Le graphe n'est pas connexe.")

            print(
                "Nombre de composantes connexes :",
                len(composantes)
            )

            for i, composante in enumerate(composantes):

                print(
                    f"Composante {i+1} :",
                    ", ".join(composante)
                )

    return connexe


# ==================================================
# 8. Correction de la non-connexité
# ==================================================

def rendre_connexe(A, base, verbose=True):

    n = len(A)
    m = len(A[0])

    # Ne pas modifier directement la base originale
    base = set(base)

    # Vérification préalable de l'acyclicité
    if detecter_cycle(
        base, n, m, verbose=False
    ) is not None:

        raise ValueError(
            "Le graphe doit etre acyclique."
        )

    composantes = composantes_connexes(
        base, n, m, verbose=False
    )

    if len(composantes) == 1:

        if verbose:
            print("Le graphe est deja connexe.")

        return base

    # Identifier la composante de chaque sommet
    groupes = {}
    appartenance = {}

    for k, composante in enumerate(composantes):

        groupes[k] = set(composante)

        for sommet in composante:
            appartenance[sommet] = k

    # Recherche des arêtes reliant
    # deux composantes différentes
    candidates = []

    for i in range(n):

        for j in range(m):

            fournisseur = f"P{i+1}"
            client = f"C{j+1}"

            if (
                appartenance[fournisseur]
                != appartenance[client]
            ):

                candidates.append((A[i][j], i, j))

    # Classement par coût croissant
    candidates.sort()

    for cout, i, j in candidates:

        fournisseur = f"P{i+1}"
        client = f"C{j+1}"

        groupe_p = appartenance[fournisseur]
        groupe_c = appartenance[client]

        # Ignorer les arêtes qui créeraient un cycle
        if groupe_p == groupe_c:
            continue

        # Ajout d'une arête de base de quantité nulle
        base.add((i, j))

        if verbose:

            print(
                f"Ajout de l'arete : "
                f"{fournisseur} - {client}"
            )

            print("Cout unitaire :", cout)
            print("Quantite transportee : 0")

        # Fusionner la petite composante dans la grande
        if len(groupes[groupe_p]) < len(groupes[groupe_c]):

            groupe_p, groupe_c = groupe_c, groupe_p

        for sommet in groupes[groupe_c]:
            appartenance[sommet] = groupe_p

        groupes[groupe_p].update(groupes[groupe_c])

        del groupes[groupe_c]

        # Arrêter lorsque le graphe devient connexe
        if len(groupes) == 1:
            break

    if verbose:

        print(
            "Le graphe est maintenant connexe "
            "et acyclique."
        )

        print(
            "Nombre d'aretes de base :",
            len(base)
        )

    return base
