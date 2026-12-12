
import matplotlib.pyplot as plt
import networkx as nx
import numpy as np


# ==================================================
# 1. Visualisation du graphe biparti
# ==================================================

def dessiner_graphe(A, B, base, titre="Graphe de transport"):

    n = len(A)
    m = len(A[0])

    G = nx.Graph()

    fournisseurs = [f"P{i+1}" for i in range(n)]
    clients = [f"C{j+1}" for j in range(m)]

    G.add_nodes_from(fournisseurs, bipartite=0)
    G.add_nodes_from(clients, bipartite=1)

    positions = {}

    for i in range(n):
        positions[f"P{i+1}"] = (
            0, 1 - i / max(n - 1, 1)
        )

    for j in range(m):
        positions[f"C{j+1}"] = (
            1, 1 - j / max(m - 1, 1)
        )

    aretes_positives = []
    aretes_nulles = []
    etiquettes = {}

    for i, j in sorted(base):

        u = f"P{i+1}"
        v = f"C{j+1}"

        G.add_edge(u, v)

        etiquettes[(u, v)] = f"{B[i][j]}"

        if B[i][j] > 0:
            aretes_positives.append((u, v))
        else:
            aretes_nulles.append((u, v))

    fig, ax = plt.subplots(
        figsize=(8, max(4, max(n, m) * 0.6))
    )

    nx.draw_networkx_nodes(
        G, positions,
        nodelist=fournisseurs,
        node_color="#2563eb",
        node_size=1400,
        ax=ax
    )

    nx.draw_networkx_nodes(
        G, positions,
        nodelist=clients,
        node_color="#0d9488",
        node_size=1400,
        ax=ax
    )

    nx.draw_networkx_labels(
        G, positions,
        font_color="white",
        font_weight="bold",
        ax=ax
    )

    nx.draw_networkx_edges(
        G, positions,
        edgelist=aretes_positives,
        edge_color="#64748b",
        width=2,
        ax=ax
    )

    nx.draw_networkx_edges(
        G, positions,
        edgelist=aretes_nulles,
        edge_color="#f59e0b",
        style="dashed",
        width=2,
        ax=ax
    )

    nx.draw_networkx_edge_labels(
        G, positions,
        edge_labels=etiquettes,
        font_size=9,
        rotate=False,
        ax=ax
    )

    ax.set_title(titre, fontsize=14, fontweight="bold")
    ax.set_axis_off()

    fig.tight_layout()

    return fig


# ==================================================
# 2. Visualisation d'une matrice
# ==================================================

def dessiner_matrice(M, titre, cmap="Blues"):

    M = np.array(M)

    n, m = M.shape

    fig, ax = plt.subplots(
        figsize=(max(5, m * 0.65), max(4, n * 0.55))
    )

    image = ax.imshow(M, cmap=cmap, aspect="auto")

    ax.set_xticks(range(m))
    ax.set_yticks(range(n))

    ax.set_xticklabels(
        [f"C{j+1}" for j in range(m)]
    )

    ax.set_yticklabels(
        [f"P{i+1}" for i in range(n)]
    )

    # Affichage des valeurs dans les cellules
    for i in range(n):

        for j in range(m):

            couleur = image.cmap(image.norm(M[i, j]))

            luminosite = (
                0.299 * couleur[0]
                + 0.587 * couleur[1]
                + 0.114 * couleur[2]
            )

            ax.text(
                j, i,
                f"{M[i, j]:g}",
                ha="center",
                va="center",
                color="white" if luminosite < 0.5 else "black",
                fontsize=9
            )

    ax.set_title(titre, fontweight="bold")

    fig.colorbar(image, ax=ax)

    fig.tight_layout()

    return fig


# ==================================================
# 3. Comparaison des coûts
# ==================================================

def dessiner_comparaison(cout_initial, cout_final):

    fig, ax = plt.subplots(figsize=(7, 4))

    barres = ax.bar(
        ["Coût initial", "Coût optimal"],
        [cout_initial, cout_final],
        color=["#2563eb", "#0d9488"],
        width=0.5
    )

    ax.bar_label(
        barres,
        padding=5,
        fontweight="bold"
    )

    ax.set_ylabel("Coût de transport")

    ax.set_title(
        "Comparaison avant et après optimisation",
        fontweight="bold"
    )

    ax.set_ylim(
        0, max(cout_initial, cout_final, 1) * 1.18
    )

    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    ax.grid(axis="y", alpha=0.2)

    fig.tight_layout()

    return fig
