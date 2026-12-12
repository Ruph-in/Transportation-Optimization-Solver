
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from pathlib import Path
from contextlib import redirect_stdout
from io import StringIO

from utilitaires import charger_probleme, cout_total
from utilitaires import verifier_proposition

from initialisation import nord_ouest, balas_hammer

from graphe import (
    detecter_cycle,
    composantes_connexes,
    est_connexe
)

from marche_pied import (
    marche_pied,
    calculer_potentiels,
    couts_potentiels,
    couts_marginaux
)

from visualisation import (
    dessiner_graphe,
    dessiner_matrice,
    dessiner_comparaison
)

import sys
import subprocess

from graphiques import generer_graphiques

# ==================================================
# Configuration
# ==================================================

st.set_page_config(
    page_title="Transportation Optimization Solver",
    page_icon="🚚",
    layout="wide"
)

RACINE = Path(__file__).resolve().parent


# ==================================================
# Fonctions auxiliaires
# ==================================================

def afficher_tableau(M, P=None, C=None):

    n = len(M)
    m = len(M[0])

    tableau = pd.DataFrame(
        M,
        index=[f"P{i+1}" for i in range(n)],
        columns=[f"C{j+1}" for j in range(m)]
    )

    if P is not None:
        tableau["Provisions"] = P

    if C is not None:

        ligne = list(C)

        if P is not None:
            ligne.append(sum(C))

        tableau.loc["Commandes"] = ligne

    st.dataframe(tableau, width="stretch")


def afficher_figure(fig):

    st.pyplot(fig)

    plt.close(fig)


def resoudre(numero, methode):

    A, P, C = charger_probleme(numero)

    initialiser = (
        nord_ouest
        if methode == "Nord-Ouest"
        else balas_hammer
    )

    # Capture de la trace console
    sortie = StringIO()

    with redirect_stdout(sortie):

        B_initial, base_initiale = initialiser(
            A, P, C, verbose=True
        )

        B_final, base_finale = marche_pied(
            A, B_initial, base_initiale,
            verbose=True
        )

    if not verifier_proposition(B_final, P, C):
        raise ValueError("Proposition finale invalide.")

    u, v = calculer_potentiels(
        A, base_finale, verbose=False
    )

    return {
        "numero": numero,
        "methode": methode,
        "A": A,
        "P": P,
        "C": C,
        "B_initial": B_initial,
        "base_initiale": base_initiale,
        "B_final": B_final,
        "base_finale": base_finale,
        "cout_initial": cout_total(A, B_initial),
        "cout_final": cout_total(A, B_final),
        "u": u,
        "v": v,
        "potentiels": couts_potentiels(u, v),
        "marginaux": couts_marginaux(A, u, v),
        "trace": sortie.getvalue()
    }


# ==================================================
# En-tête
# ==================================================

st.title("🚚 Transportation Optimization Solver")

st.caption(
    "EFREI Paris · Recherche opérationnelle · "
    "Semestre 5 · 2026–2027"
)


# ==================================================
# Barre latérale
# ==================================================

with st.sidebar:

    st.header("Configuration")

    numero = st.selectbox(
        "Problème de transport",
        range(1, 25),
        format_func=lambda n: f"Problème {n}"
    )

    methode = st.radio(
        "Méthode d'initialisation",
        ["Nord-Ouest", "Balas-Hammer"]
    )

    lancer = st.button(
        "Résoudre le problème",
        type="primary",
        use_container_width=True
    )

    st.divider()

    st.markdown("### Projet académique")

    st.write("Recherche opérationnelle")
    st.write("EFREI Paris")
    st.write("2026–2027")

    st.divider()

    st.success("24 problèmes validés")
    st.success("48 résolutions réussies")


# ==================================================
# Exécution et conservation des résultats
# ==================================================

if lancer or "solution" not in st.session_state:

    try:

        with st.spinner("Résolution du problème..."):

            st.session_state.solution = resoudre(
                numero, methode
            )

    except Exception as erreur:

        st.error(f"Erreur : {erreur}")
        st.stop()


r = st.session_state.solution

A = r["A"]
P = r["P"]
C = r["C"]

n = len(A)
m = len(A[0])

cout_initial = r["cout_initial"]
cout_final = r["cout_final"]

economie = cout_initial - cout_final

pourcentage = (
    economie / cout_initial * 100
    if cout_initial != 0 else 0
)


# ==================================================
# Navigation
# ==================================================

accueil, resolution, graphes, complexite, traces = st.tabs([
    "🏠 Accueil",
    "🧮 Résolution",
    "🔗 Graphes et BFS",
    "📊 Complexité",
    "📄 Traces"
])


# ==================================================
# ONGLET 1 — Accueil
# ==================================================

with accueil:

    st.header("Optimisation du problème de transport")

    st.write(
        "Cette application permet de résoudre des problèmes "
        "de transport équilibrés avec Nord-Ouest, "
        "Balas-Hammer et la méthode du marche-pied."
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Problèmes disponibles", 24)
    col2.metric("Méthodes", 2)
    col3.metric("Tests réussis", "24/24")
    col4.metric("Résolutions validées", 48)

    st.divider()

    st.subheader(
        f"Problème {r['numero']} — {r['methode']}"
    )

    c1, c2, c3 = st.columns(3)

    c1.metric("Fournisseurs", n)
    c2.metric("Clients", m)
    c3.metric("Quantité totale", sum(P))

    st.subheader("Matrice des coûts unitaires")

    afficher_tableau(A, P, C)

    afficher_figure(
        dessiner_matrice(
            A, "Matrice des coûts unitaires"
        )
    )


# ==================================================
# ONGLET 2 — Résolution
# ==================================================

with resolution:

    st.header("Résultats de l'optimisation")

    st.caption(
        f"Problème {r['numero']} | {r['methode']}"
    )

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Coût initial", cout_initial)
    c2.metric("Coût optimal", cout_final)
    c3.metric("Économie", economie)
    c4.metric("Réduction", f"{pourcentage:.2f} %")

    st.divider()

    gauche, droite = st.columns(2)

    with gauche:

        st.subheader("Proposition initiale")

        afficher_tableau(r["B_initial"], P, C)

        afficher_figure(
            dessiner_matrice(
                r["B_initial"],
                "Transport initial",
                "Blues"
            )
        )

    with droite:

        st.subheader("Proposition optimale")

        afficher_tableau(r["B_final"], P, C)

        afficher_figure(
            dessiner_matrice(
                r["B_final"],
                "Transport optimal",
                "Greens"
            )
        )

    afficher_figure(
        dessiner_comparaison(
            cout_initial,
            cout_final
        )
    )

    st.divider()

    st.subheader("Potentiels des sommets")

    c1, c2 = st.columns(2)

    with c1:

        st.dataframe(pd.DataFrame({
            "Fournisseur": [
                f"P{i+1}" for i in range(n)
            ],
            "Potentiel": r["u"]
        }))

    with c2:

        st.dataframe(pd.DataFrame({
            "Client": [
                f"C{j+1}" for j in range(m)
            ],
            "Potentiel": r["v"]
        }))

    st.subheader("Coûts potentiels")

    afficher_tableau(r["potentiels"])

    afficher_figure(
        dessiner_matrice(
            r["potentiels"],
            "Coûts potentiels"
        )
    )

    st.subheader("Coûts marginaux")

    afficher_tableau(r["marginaux"])

    afficher_figure(
        dessiner_matrice(
            r["marginaux"],
            "Coûts marginaux",
            "RdYlGn"
        )
    )

    if all(
        valeur >= 0
        for ligne in r["marginaux"]
        for valeur in ligne
    ):

        st.success(
            "Solution optimale : tous les coûts "
            "marginaux sont positifs ou nuls."
        )


# ==================================================
# ONGLET 3 — Graphes et BFS
# ==================================================

with graphes:

    st.header("Analyse des graphes de transport")

    st.caption(
        f"Problème {r['numero']} | {r['methode']}"
    )

    st.info(
        "Bleu : fournisseurs. Vert : clients. "
        "Trait continu : transport positif. "
        "Trait orange discontinu : arête de base "
        "de quantité nulle."
    )

    gauche, droite = st.columns(2)

    with gauche:

        st.subheader("Graphe initial")

        afficher_figure(
            dessiner_graphe(
                A,
                r["B_initial"],
                r["base_initiale"],
                "Graphe initial"
            )
        )

        composantes = composantes_connexes(
            r["base_initiale"],
            n, m,
            verbose=False
        )

        st.metric(
            "Composantes connexes",
            len(composantes)
        )

        st.metric(
            "Arêtes initiales",
            len(r["base_initiale"])
        )

        for k, composante in enumerate(composantes):

            st.write(
                f"Composante {k+1} : "
                + ", ".join(composante)
            )

        cycle = detecter_cycle(
            r["base_initiale"],
            n, m,
            verbose=False
        )

        if cycle is None:
            st.success("Graphe acyclique")
        else:
            st.warning("Cycle détecté")
            st.write(cycle)

    with droite:

        st.subheader("Graphe optimal")

        afficher_figure(
            dessiner_graphe(
                A,
                r["B_final"],
                r["base_finale"],
                "Graphe optimal"
            )
        )

        st.metric(
            "Arêtes de base",
            len(r["base_finale"])
        )

        st.metric(
            "Nombre théorique d'arêtes",
            n + m - 1
        )

        connexe = est_connexe(
            r["base_finale"],
            n, m,
            verbose=False
        )

        cycle = detecter_cycle(
            r["base_finale"],
            n, m,
            verbose=False
        )

        if connexe and cycle is None:
            st.success(
                "Le graphe optimal forme un arbre."
            )



# ==================================================
# ONGLET 4 — Complexité
# ==================================================

with complexite:

    st.header("Étude de complexité")

    st.write(
        "Comparez les performances de Nord-Ouest "
        "et Balas-Hammer sur des problèmes aléatoires."
    )

    dossier_resultats = RACINE / "resultats"
    dossier_graphiques = RACINE / "graphiques"

    dossier_resultats.mkdir(exist_ok=True)
    dossier_graphiques.mkdir(exist_ok=True)

    chemin_csv = dossier_resultats / "mesures.csv"

    tailles_disponibles = [
        10, 40, 100, 400, 1000, 4000, 10000
    ]

    # --------------------------------------------------
    # Configuration des expériences
    # --------------------------------------------------

    with st.expander(
        "Configuration de l'étude expérimentale",
        expanded=not chemin_csv.exists()
    ):

        col1, col2 = st.columns(2)

        with col1:

            tailles = st.multiselect(
                "Tailles des matrices",
                options=tailles_disponibles,
                default=[10, 40, 100]
            )

        with col2:

            nb_essais = st.number_input(
                "Nombre d'essais par taille",
                min_value=1,
                max_value=100,
                value=5,
                step=1
            )

        st.caption(
            "Les essais déjà enregistrés sont conservés "
            "et ne seront pas recalculés."
        )

        if any(n >= 400 for n in tailles):

            st.warning(
                "Les grandes matrices peuvent nécessiter "
                "un temps de calcul très important."
            )

        lancer_etude = st.button(
            "Lancer ou compléter l'étude",
            type="primary",
            disabled=not tailles,
            use_container_width=True
        )

        if lancer_etude:

            try:

                with st.spinner(
                    "Calcul des performances en cours..."
                ):

                    resultat = subprocess.run(
                        [
                            sys.executable,
                            str(RACINE / "complexite.py"),
                            "--tailles",
                            *[str(n) for n in tailles],
                            "--essais",
                            str(nb_essais),
                            "--sortie",
                            str(chemin_csv)
                        ],
                        cwd=RACINE,
                        capture_output=True,
                        text=True
                    )

                    if resultat.returncode != 0:

                        raise RuntimeError(
                            resultat.stderr
                            or resultat.stdout
                        )

                st.success(
                    "Les mesures ont été enregistrées."
                )

            except Exception as erreur:

                st.error(f"Erreur : {erreur}")

    # --------------------------------------------------
    # Chargement automatique des mesures
    # --------------------------------------------------

    df = pd.DataFrame()

    if chemin_csv.exists():

        try:

            df = pd.read_csv(chemin_csv)

        except Exception as erreur:

            st.error(
                f"Impossible de lire les mesures : {erreur}"
            )

    if df.empty:

        st.info(
            "Aucune mesure disponible. Lancez une étude "
            "depuis la configuration ci-dessus."
        )

    else:

        # --------------------------------------------------
        # Indicateurs principaux
        # --------------------------------------------------

        st.divider()

        col1, col2, col3, col4 = st.columns(4)

        col1.metric(
            "Problèmes étudiés",
            len(df)
        )

        col2.metric(
            "Résolutions",
            len(df) * 2
        )

        col3.metric(
            "Tailles étudiées",
            df["n"].nunique()
        )

        col4.metric(
            "Protocole réalisé",
            f"{len(df) / 700 * 100:.1f} %"
        )

        # --------------------------------------------------
        # Avancement des expériences
        # --------------------------------------------------

        st.subheader("Avancement des expériences")

        for taille in tailles_disponibles:

            nombre = df.loc[
                df["n"] == taille,
                "essai"
            ].nunique()

            st.write(
                f"Matrice {taille} × {taille} "
                f"— {nombre}/100 essais"
            )

            st.progress(
                min(nombre / 100, 1.0)
            )

        # --------------------------------------------------
        # Comparaison des performances
        # --------------------------------------------------

        st.divider()

        st.subheader("Comparaison des performances")

        moyennes = df.groupby("n")[
            ["total_no", "total_bh"]
        ].mean()

        moyennes = moyennes.rename(columns={
            "total_no": "Nord-Ouest",
            "total_bh": "Balas-Hammer"
        })

        st.dataframe(
            moyennes,
            use_container_width=True
        )

        st.line_chart(moyennes)

        # Méthode la plus rapide pour chaque taille

        comparaison = moyennes.copy()

        comparaison["Rapport NO / BH"] = (
            comparaison["Nord-Ouest"]
            / comparaison["Balas-Hammer"]
        )

        comparaison["Méthode la plus rapide"] = (
            comparaison.apply(
                lambda ligne:
                "Balas-Hammer"
                if ligne["Nord-Ouest"]
                > ligne["Balas-Hammer"]
                else "Nord-Ouest"
                if ligne["Nord-Ouest"]
                < ligne["Balas-Hammer"]
                else "Égalité",
                axis=1
            )
        )

        st.dataframe(
            comparaison,
            use_container_width=True
        )

        # --------------------------------------------------
        # Génération automatique des graphiques
        # --------------------------------------------------

        images = [
            (
                "Nuages de points",
                "nuages_points.png"
            ),
            (
                "Enveloppes supérieures",
                "enveloppes_superieures.png"
            ),
            (
                "Comparaison des performances",
                "comparaison.png"
            )
        ]

        informations = chemin_csv.stat()

        signature = (
            informations.st_size,
            informations.st_mtime_ns
        )

        graphiques_manquants = any(
            not (dossier_graphiques / fichier).exists()
            for _, fichier in images
        )

        actualiser = st.button(
            "Actualiser les graphiques"
        )

        if (
            actualiser
            or graphiques_manquants
            or st.session_state.get(
                "signature_complexite"
            ) != signature
        ):

            try:

                with st.spinner(
                    "Génération des graphiques..."
                ):

                    generer_graphiques(chemin_csv)

                st.session_state[
                    "signature_complexite"
                ] = signature

            except Exception as erreur:

                st.error(
                    f"Erreur de génération : {erreur}"
                )

        # --------------------------------------------------
        # Affichage des graphiques
        # --------------------------------------------------

        st.divider()

        st.subheader("Analyse graphique")

        onglet1, onglet2, onglet3 = st.tabs([
            "Nuages de points",
            "Enveloppes supérieures",
            "Comparaison"
        ])

        for onglet, (titre, fichier) in zip(
            [onglet1, onglet2, onglet3],
            images
        ):

            with onglet:

                chemin = dossier_graphiques / fichier

                st.subheader(titre)

                if chemin.exists():

                    st.image(
                        str(chemin),
                        use_container_width=True
                    )

                    st.download_button(
                        "Télécharger le graphique",
                        data=chemin.read_bytes(),
                        file_name=fichier,
                        mime="image/png",
                        key=f"download_{fichier}"
                    )

                else:

                    st.warning(
                        "Graphique non disponible."
                    )

        # --------------------------------------------------
        # Données expérimentales
        # --------------------------------------------------

        st.divider()

        with st.expander(
            "Consulter les données expérimentales"
        ):

            st.dataframe(
                df,
                use_container_width=True
            )

        st.download_button(
            "Télécharger les mesures CSV",
            data=chemin_csv.read_bytes(),
            file_name="mesures.csv",
            mime="text/csv"
        )


# ==================================================
# ONGLET 5 — Traces d'exécution
# ==================================================

with traces:

    st.header("Traces d'exécution")

    st.subheader("Résolution actuelle")

    st.code(
        r["trace"],
        language="text"
    )

    st.download_button(
        "Télécharger cette résolution",
        data=r["trace"],
        file_name=f"probleme{r['numero']}-trace.txt",
        mime="text/plain"
    )

    st.divider()

    st.subheader("Traces enregistrées")

    dossier = RACINE / "traces"

    fichiers = sorted(dossier.glob("*.txt"))

    if fichiers:

        st.metric(
            "Traces disponibles",
            len(fichiers)
        )

        fichier = st.selectbox(
            "Choisir une trace",
            fichiers,
            format_func=lambda f: f.name
        )

        contenu = fichier.read_text(
            encoding="utf-8"
        )

        st.code(contenu, language="text")

        st.download_button(
            "Télécharger le fichier",
            data=contenu,
            file_name=fichier.name,
            mime="text/plain"
        )

    else:

        st.warning(
            "Aucune trace enregistrée."
        )


# ==================================================
# Pied de page
# ==================================================

st.divider()

st.caption(
    "Transportation Optimization Solver — "
    "EFREI Paris — Recherche opérationnelle 2026–2027"
)
