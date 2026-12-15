
from utilitaires import (
    charger_probleme,
    cout_total,
    verifier_proposition
)

from graphe import (
    detecter_cycle,
    est_connexe
)

from marche_pied import calculer_potentiels
from main import resoudre_probleme


# ==================================================
# 1. Vérification d'une solution optimale
# ==================================================

def verifier_solution(A, B, P, C, base):

    n = len(A)
    m = len(A[0])

    # Vérification des contraintes de transport
    if not verifier_proposition(B, P, C):
        raise AssertionError("Proposition invalide.")

    # Vérification du nombre d'arêtes
    if len(base) != n + m - 1:
        raise AssertionError("Nombre d'aretes incorrect.")

    # Vérification des quantités hors base
    for i in range(n):
        for j in range(m):

            if B[i][j] > 0 and (i, j) not in base:

                raise AssertionError(
                    "Quantite positive hors base."
                )

    # Vérification de l'acyclicité
    if detecter_cycle(base, n, m, verbose=False) is not None:

        raise AssertionError("Le graphe contient un cycle.")

    # Vérification de la connexité
    if not est_connexe(base, n, m, verbose=False):

        raise AssertionError("Le graphe est non connexe.")

    # Calcul des potentiels
    u, v = calculer_potentiels(
        A, base, verbose=False
    )

    # Vérification du critère d'optimalité
    for i in range(n):

        for j in range(m):

            marginal = A[i][j] - u[i] + v[j]

            if marginal < 0:

                raise AssertionError(
                    "La solution n'est pas optimale."
                )

            if (i, j) in base and marginal != 0:

                raise AssertionError(
                    "Potentiels incompatibles avec la base."
                )

    # Vérification de l'égalité des coûts primal et dual
    cout_primal = cout_total(A, B)

    cout_dual = (
            sum(P[i] * u[i] for i in range(n))
            - sum(C[j] * v[j] for j in range(m))
    )

    if cout_primal != cout_dual:

        raise AssertionError(
            "Les couts primal et dual sont differents."
        )

    return True


# ==================================================
# 2. Test d'un problème avec les deux méthodes
# ==================================================

def tester_probleme(numero):

    A, P, C = charger_probleme(numero)

    # Résolution avec Nord-Ouest
    B_no, base_no = resoudre_probleme(
        numero, "no", verbose=False
    )

    verifier_solution(A, B_no, P, C, base_no)

    cout_no = cout_total(A, B_no)

    # Résolution avec Balas-Hammer
    B_bh, base_bh = resoudre_probleme(
        numero, "bh", verbose=False
    )

    verifier_solution(A, B_bh, P, C, base_bh)

    cout_bh = cout_total(A, B_bh)

    # Les deux méthodes doivent atteindre le même coût
    if cout_no != cout_bh:

        raise AssertionError(
            "Les deux methodes donnent des couts differents."
        )

    # Vérification d'un résultat connu
    if numero == 1 and cout_no != 3000:

        raise AssertionError(
            "Le cout optimal attendu est 3000."
        )

    return cout_no, cout_bh


# ==================================================
# 3. Exécution des tests sur les 24 problèmes
# ==================================================

def lancer_tests():

    reussites = 0
    echecs = 0

    print("\n===== TESTS DES 24 PROBLEMES =====\n")

    print(
        f"{'Probleme':<12}"
        f"{'Nord-Ouest':>15}"
        f"{'Balas-Hammer':>18}"
        f"{'Statut':>12}"
    )

    print("-" * 57)

    for numero in range(1, 25):

        try:

            cout_no, cout_bh = tester_probleme(numero)

            print(
                f"{numero:<12}"
                f"{cout_no:>15}"
                f"{cout_bh:>18}"
                f"{'OK':>12}"
            )

            reussites += 1

        except Exception as erreur:

            print(f"Probleme {numero} : ECHEC")
            print("Erreur :", erreur)

            echecs += 1

    print("\n========================================")
    print("Problemes testes :", reussites + echecs)
    print("Tests reussis :", reussites)
    print("Tests echoues :", echecs)
    print("========================================")

    return echecs == 0


if __name__ == "__main__":

    succes = lancer_tests()

    raise SystemExit(0 if succes else 1)
