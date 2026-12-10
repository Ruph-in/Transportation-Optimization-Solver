from collections import deque

import numpy as np

BLOC = 256  # lignes traitées à la fois (limite la mémoire pour les grands n)


# ---------------------------------------------------------------- Affichage
def nom(s, n):
    return f"P{s + 1}" if s < n else f"C{s - n + 1}"


def arete(i, j):
    return f"(P{i + 1}, C{j + 1})"


def afficher_table(titre, cellules, droite=None, bas=None):
    """Tableau aligné : toutes les colonnes ont la même largeur."""
    n, m = len(cellules), len(cellules[0])
    lignes = [[""] + [f"C{j + 1}" for j in range(m)]]
    lignes += [[f"P{i + 1}"] + [str(x) for x in cellules[i]] for i in range(n)]
    if droite is not None:
        lignes[0].append("Provisions")
        for i in range(n):
            lignes[i + 1].append(str(droite[i]))
    if bas is not None:
        total = [str(sum(int(x) for x in droite))] if droite is not None else []
        lignes.append(["Commandes"] + [str(x) for x in bas] + total)
    largeur = max(len(x) for ligne in lignes for x in ligne)
    trait = "+" + "+".join(["-" * (largeur + 2)] * len(lignes[0])) + "+"
    print(f"\n{titre}")
    print(trait)
    for ligne in lignes:
        print("| " + " | ".join(x.rjust(largeur) for x in ligne) + " |")
        print(trait)


def afficher_proposition(b, base, p, c):
    n, m = b.shape
    cellules = [[int(b[i, j]) if n + j in base[i] else "." for j in range(m)]
                for i in range(n)]
    afficher_table("Proposition de transport (. = hors base)", cellules, p, c)


def cout_total(couts, b):
    lignes, colonnes = np.nonzero(b)
    return int(np.dot(np.asarray(couts)[lignes, colonnes].astype(np.int64),
                      b[lignes, colonnes]))


# ---------------------------------------------------------------- Graphe
def chercher_cycle(base):
    """Parcours en largeur. Renvoie les sommets d'un cycle, ou None."""
    parent = {}
    for depart in range(len(base)):
        if depart in parent:
            continue
        parent[depart] = None
        file = deque([depart])
        while file:
            s = file.popleft()
            for v in base[s]:
                if v not in parent:
                    parent[v] = s
                    file.append(v)
                elif v != parent[s]:
                    # On remonte jusqu'au premier ancêtre commun
                    chemin_s = [s]
                    while parent[chemin_s[-1]] is not None:
                        chemin_s.append(parent[chemin_s[-1]])
                    chemin_v = [v]
                    while chemin_v[-1] not in chemin_s:
                        chemin_v.append(parent[chemin_v[-1]])
                    k = chemin_s.index(chemin_v[-1])
                    return chemin_s[:k + 1] + chemin_v[:-1][::-1]
    return None


def parcours(base, depart):
    """Parcours en largeur : renvoie {sommet: parent} dans l'ordre de visite."""
    parent = {depart: None}
    file = deque([depart])
    while file:
        s = file.popleft()
        for v in base[s]:
            if v not in parent:
                parent[v] = s
                file.append(v)
    return parent


def composantes(base):
    vus, resultat = set(), []
    for s in range(len(base)):
        if s not in vus:
            comp = list(parcours(base, s))
            vus.update(comp)
            resultat.append(comp)
    return resultat


def completer(a, base, comps, verbose):
    """Relie les composantes avec les arêtes de coûts croissants (valeur 0)."""
    n, m = a.shape
    groupe = np.empty(n + m, dtype=np.int64)
    for k, comp in enumerate(comps):
        groupe[comp] = k
    chef = list(range(len(comps)))

    def trouver(x):
        while chef[x] != x:
            chef[x] = chef[chef[x]]
            x = chef[x]
        return x

    restant = len(comps) - 1
    for cout in range(int(a.min()), int(a.max()) + 1):
        lignes, colonnes = np.nonzero(a == cout)
        utiles = groupe[lignes] != groupe[n + colonnes]
        for i, j in zip(lignes[utiles].tolist(), colonnes[utiles].tolist()):
            x, y = trouver(groupe[i]), trouver(groupe[n + j])
            if x != y:
                chef[x] = y
                base[i].add(n + j)
                base[n + j].add(i)
                if verbose:
                    print(f"  Arête ajoutée : {arete(i, j)}, coût {cout}, quantité 0")
                restant -= 1
                if restant == 0:
                    return


# ---------------------------------------------------------------- Cycles
def cases_du_cycle(sommets, n):
    """Transforme une suite de sommets (cycle fermé) en cases (i, j)."""
    cases = []
    for s, t in zip(sommets, sommets[1:] + sommets[:1]):
        i, c = (s, t) if s < n else (t, s)
        cases.append((i, c - n))
    return cases


def maximiser(b, base, cases, verbose):
    """cases : signes alternés + - + - ... Renvoie delta."""
    n = b.shape[0]
    moins = cases[1::2]
    delta = min(int(b[x]) for x in moins)
    if verbose:
        print("  Conditions sur le cycle :")
        for k, (i, j) in enumerate(cases):
            signe = "+" if k % 2 == 0 else "-"
            condition = "" if k % 2 == 0 else f" >= 0, donc delta <= {b[i, j]}"
            print(f"    {arete(i, j)} : {b[i, j]} {signe} delta{condition}")
        print(f"  delta = {delta}")
    for k, case in enumerate(cases):
        b[case] += delta if k % 2 == 0 else -delta

    vides = sorted(x for x in moins if b[x] == 0)
    # Pivot dégénéré (delta = 0) : une seule arête sort, la base reste un arbre
    if delta == 0:
        vides = vides[:1]
    for i, j in vides:
        base[i].discard(n + j)
        base[n + j].discard(i)
        if verbose:
            print(f"  Arête supprimée : {arete(i, j)}")
    return delta


def rendre_arbre(a, b, base, p, c, verbose):
    """Supprime les cycles puis rend le graphe connexe."""
    n = a.shape[0]
    cycle = chercher_cycle(base)
    if cycle is None and verbose:
        print("Test d'acyclicité (BFS) : acyclique")
    while cycle is not None:
        cases = cases_du_cycle(cycle, n)
        # On oriente le cycle pour que le coût n'augmente pas
        if sum((-1) ** k * int(a[x]) for k, x in enumerate(cases)) > 0:
            cases = cases[1:] + cases[:1]
        if verbose:
            print("Cycle détecté : " + " - ".join(nom(s, n) for s in cycle + cycle[:1]))
        maximiser(b, base, cases, verbose)
        cycle = chercher_cycle(base)

    comps = composantes(base)
    if len(comps) == 1:
        if verbose:
            print("Test de connexité (BFS) : connexe")
        return
    if verbose:
        print(f"Test de connexité (BFS) : non connexe, {len(comps)} sous-graphes")
        for k, comp in enumerate(comps, 1):
            print(f"  Sous-graphe {k} : " + ", ".join(nom(s, n) for s in sorted(comp)))
    completer(a, base, comps, verbose)
    if verbose:
        afficher_proposition(b, base, p, c)


# ---------------------------------------------------------------- Potentiels
def potentiels(a, base):
    """E(Pi) - E(Cj) = a[i, j] sur les arêtes de la base, avec E(P1) = 0."""
    n = a.shape[0]
    e = [0] * len(base)
    for s, pere in parcours(base, 0).items():
        if pere is None:
            continue
        if s >= n:  # client découvert depuis un fournisseur
            e[s] = e[pere] - int(a[pere, s - n])
        else:       # fournisseur découvert depuis un client
            e[s] = e[pere] + int(a[s, pere - n])
    return np.array(e[:n], dtype=np.int64), np.array(e[n:], dtype=np.int64)


def arete_ameliorante(a, u, v, bland):
    """Coût marginal le plus négatif (ou le premier négatif si bland)."""
    meilleur, case = 0, None
    for debut in range(0, a.shape[0], BLOC):
        marg = a[debut:debut + BLOC] - u[debut:debut + BLOC, None] + v
        if bland:
            negatifs = np.flatnonzero(marg < 0)
            if negatifs.size:
                i, j = divmod(int(negatifs[0]), a.shape[1])
                return (debut + i, j), int(marg[i, j])
        else:
            k = int(marg.argmin())
            i, j = divmod(k, a.shape[1])
            if marg[i, j] < meilleur:
                meilleur, case = int(marg[i, j]), (debut + i, j)
    return case, meilleur


# ---------------------------------------------------------------- Algorithme
def marche_pied(couts, provisions, commandes, proposition, verbose=False):
    a = np.asarray(couts)
    b = np.array(proposition, dtype=np.int64)  # copie
    p = np.asarray(provisions, dtype=np.int64)
    c = np.asarray(commandes, dtype=np.int64)
    n, m = a.shape
    if (b.shape != (n, m) or (b < 0).any()
            or not np.array_equal(b.sum(axis=1), p)
            or not np.array_equal(b.sum(axis=0), c)):
        raise ValueError("Proposition initiale incompatible avec les contraintes")

    base = [set() for _ in range(n + m)]
    for i, j in zip(*(x.tolist() for x in np.nonzero(b))):
        base[i].add(n + j)
        base[n + j].add(i)

    iteration, degeneres = 0, 0
    while True:
        iteration += 1
        if verbose:
            print(f"\n{'=' * 20} Itération {iteration} {'=' * 20}")
            afficher_proposition(b, base, p, c)
            print(f"Coût total : {cout_total(a, b)}")
            aretes = sum(len(x) for x in base) // 2
            degeneree = len(composantes(base)) > 1 or aretes != n + m - 1
            print(f"Arêtes : {aretes}, attendu : {n + m - 1} -> "
                  + ("dégénérée" if degeneree else "non dégénérée"))

        rendre_arbre(a, b, base, p, c, verbose)
        u, v = potentiels(a, base)
        # Règle de Bland après trop de pivots dégénérés : évite de boucler
        bland = degeneres > n + m
        case, valeur = arete_ameliorante(a, u, v, bland)

        if verbose:
            print("\nPotentiels : " + ", ".join(
                f"E({nom(s, n)}) = {x}" for s, x in enumerate(u.tolist() + v.tolist())))
            potentiel = u[:, None] - v
            afficher_table("Coûts potentiels", potentiel.tolist())
            afficher_table("Coûts marginaux", (a - potentiel).tolist())

        if case is None:
            break

        i, j = case
        # Chemin dans l'arbre de Cj vers Pi : avec (Pi, Cj), il forme le cycle
        parent = parcours(base, n + j)
        chemin = [i]
        while parent[chemin[-1]] is not None:
            chemin.append(parent[chemin[-1]])
        cycle = [i] + chemin[::-1][:-1]
        if verbose:
            print(f"\nArête améliorante : {arete(i, j)}, coût marginal {valeur}")
            print("Cycle formé : " + " - ".join(nom(s, n) for s in cycle + cycle[:1]))
        base[i].add(n + j)
        base[n + j].add(i)
        delta = maximiser(b, base, cases_du_cycle(cycle, n), verbose)
        degeneres = degeneres + 1 if delta == 0 else 0

    if verbose:
        print("\nTous les coûts marginaux sont positifs ou nuls : proposition optimale")
        afficher_proposition(b, base, p, c)
        print(f"Coût total optimal : {cout_total(a, b)}")
    return b


# Exemple de l'énoncé (figure 1.1), à partir de Nord-Ouest
if __name__ == "__main__":
    marche_pied(
        [[30, 20, 20], [10, 50, 20], [50, 40, 30], [30, 20, 30]],
        [450, 250, 250, 450],
        [500, 600, 300],
        [[450, 0, 0], [50, 200, 0], [0, 250, 0], [0, 150, 300]],
        verbose=True,
    )