
<div align="center">

# 🚚 Transportation Optimization Solver

### Recherche opérationnelle · Théorie des graphes · Optimisation

**Trouver le meilleur plan de transport au coût le plus faible.**

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Interface-Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Tests](https://img.shields.io/badge/Tests-24%2F24-2EA44F?style=for-the-badge)

![EFREI Paris](https://img.shields.io/badge/EFREI_Paris-2026--2027-003366?style=flat-square)
![Semestre](https://img.shields.io/badge/Semestre-S5-555555?style=flat-square)
![Équipe](https://img.shields.io/badge/Équipe-6_étudiants-7C3AED?style=flat-square)

<br>

[![Launch Application](https://img.shields.io/badge/Launch_Application-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://ruph-in-transportation-optimization-solver-app-2sphtr.streamlit.app)

*Accédez directement à l'application en ligne, sans installation.*

<br>

[Présentation](#présentation) · [Algorithmes](#algorithmes) · [Guide d'utilisation](#guide-dutilisation) · [Résultats](#résultats-et-validation) · [Structure](#structure-du-projet)

</div>

---


## Présentation

Ce projet a été réalisé par six étudiants ingénieurs de l'**EFREI Paris**, dans le cadre du cours de recherche opérationnelle du semestre 5, pour l'année universitaire 2026–2027.

L'objectif est de résoudre des problèmes de transport : comment répartir des marchandises entre plusieurs fournisseurs et plusieurs clients, tout en respectant les quantités disponibles, les commandes et en minimisant le coût total ?

Le programme traite les problèmes équilibrés, c'est-à-dire ceux pour lesquels la quantité totale disponible est égale à la quantité totale demandée. Il construit un premier plan de transport, analyse sa structure sous forme de graphe, puis améliore le plan jusqu'à obtenir une solution optimale.

L'ensemble est accessible depuis une **application web locale** réalisée avec Streamlit. Le programme en ligne de commande reste également disponible. L'application réunit la résolution, les représentations graphiques, les expériences de complexité et la consultation des traces d'exécution.

### Le modèle mathématique

| Symbole | Signification |
| :---: | --- |
| $A$ | Matrice des coûts unitaires de transport |
| $B$ | Matrice des quantités transportées |
| $P$ | Quantités disponibles chez les fournisseurs |
| $C$ | Quantités demandées par les clients |

Pour $n$ fournisseurs et $m$ clients, le coût à minimiser est :

$$
Z = \sum_{i=1}^{n}\sum_{j=1}^{m} a_{ij}b_{ij}
$$

Chaque fournisseur doit livrer toute sa quantité disponible, chaque client doit recevoir sa commande et aucune quantité transportée ne peut être négative.

## Algorithmes

| Méthode | Rôle |
| --- | --- |
| **Nord-Ouest (NO)** | Construit un premier plan réalisable en partant du coin supérieur gauche de la matrice. Rapide, mais ne tient pas compte des coûts. |
| **Balas-Hammer (BH)** | Construit un premier plan en comparant les coûts des lignes et des colonnes. La différence entre les deux coûts les plus faibles sert de pénalité pour guider les choix. |
| **Graphes et BFS** | Représente les fournisseurs et les clients par un graphe biparti. Le parcours en largeur (BFS) permet de détecter les cycles et d'identifier les composantes connexes. |
| **Marche-pied avec potentiels** | Recherche les routes susceptibles de réduire le coût, ajuste les quantités le long des cycles et répète ces opérations jusqu'à l'optimum. |

Avant l'optimisation, la base de transport est corrigée si nécessaire : les cycles sont supprimés et des arêtes de quantité nulle peuvent être ajoutées pour obtenir un arbre connexe comportant $n+m-1$ arêtes.

Les potentiels des fournisseurs et des clients permettent de calculer les coûts marginaux $r_{ij}=a_{ij}-u_i-v_j$. Un coût marginal négatif indique une possibilité d'amélioration. Lorsque tous les coûts marginaux hors base sont positifs ou nuls, la solution réalisable est optimale. La règle de Bland est utilisée pour éviter les cycles de bases lors des pivots dégénérés.

```mermaid
flowchart TD
    A[Lecture et validation du problème] --> B{Méthode initiale}
    B --> C[Nord-Ouest]
    B --> D[Balas-Hammer]
    C --> E[Construction et correction du graphe]
    D --> E
    E --> F[Calcul des potentiels et coûts marginaux]
    F --> G{Coûts marginaux hors base non négatifs ?}
    G -- Non --> H[Ajustement des quantités sur un cycle]
    H --> F
    G -- Oui --> I[Plan optimal et coût minimum]
    classDef final fill:#DCFCE7,stroke:#15803D,color:#14532D
    class I final
```

---

## Guide d'utilisation

Le parcours suivant utilise le **problème 1** parmi les 24 problèmes fournis. Il permet de découvrir les cinq onglets de l'application, de la lecture des données jusqu'à l'analyse des performances.

### 01 · Lancer l'application depuis PyCharm

1. Ouvrir le dossier du projet dans **PyCharm** et sélectionner l'interpréteur Python du projet.
2. Ouvrir le fichier [`lancer_app.py`](lancer_app.py).
3. Faire un clic droit sur le fichier et sélectionner **Run 'lancer_app'**, ou utiliser le bouton vert ▶.
4. L'application s'ouvre dans le navigateur, normalement à l'adresse [localhost:8501](http://localhost:8501).

> Les bibliothèques nécessaires à l'interface sont Streamlit, Matplotlib, NetworkX, Pandas et NumPy. Elles doivent être disponibles dans l'interpréteur Python sélectionné. Si nécessaire, elles peuvent être ajoutées depuis les paramètres de l'interpréteur dans PyCharm.

Il n'est pas nécessaire de lancer `app.py`, `complexite.py` ou `graphiques.py` séparément pour utiliser le tableau de bord. Le fichier `lancer_app.py` démarre le serveur Streamlit dans le bon dossier de travail.

### 02 · Accueil — Sélectionner un problème

Dans le menu latéral, sélectionner **Problème 1**, choisir **Nord-Ouest**, puis cliquer sur **Résoudre le problème**.

L'onglet **Accueil** affiche les dimensions du problème, la quantité totale à transporter, la matrice des coûts et sa représentation colorée.

Le problème 1 comporte deux fournisseurs et deux clients, avec les données suivantes :

| Coût unitaire | Client C1 | Client C2 | Quantité disponible |
| :--- | ---: | ---: | ---: |
| Fournisseur P1 | 30 | 20 | 100 |
| Fournisseur P2 | 10 | 50 | 100 |
| **Commande** | **100** | **100** | **200** |

Il faut distribuer 200 unités au total. Le problème est équilibré : les fournisseurs disposent ensemble de 200 unités et les clients demandent exactement 200 unités.

### 03 · Résolution — Comprendre le plan optimal

L'onglet **Résolution** présente le plan initial, le plan optimal, leurs coûts et les économies réalisées. Les matrices colorées permettent de repérer rapidement les routes utilisées.

Avec Nord-Ouest, le premier plan envoie 100 unités de P1 vers C1 et 100 unités de P2 vers C2. Ce plan respecte les commandes, mais utilise deux routes coûteuses.

| Plan initial (quantités) | C1 | C2 |
| :--- | ---: | ---: |
| P1 | 100 | 0 |
| P2 | 0 | 100 |

Coût initial : $100\times30 + 100\times50 = 8\,000$.

La méthode du marche-pied redistribue les quantités sur les routes moins coûteuses, sans modifier les quantités totales livrées ou reçues.

| Plan optimal (quantités) | C1 | C2 |
| :--- | ---: | ---: |
| P1 | 0 | 100 |
| P2 | 100 | 0 |

Coût optimal : $100\times20 + 100\times10 = 3\,000$.

<div align="center">

| Coût initial | Coût optimal | Économie | Réduction |
| :---: | :---: | :---: | :---: |
| **8 000** | **3 000** | **5 000** | **62,5 %** |

</div>

L'onglet affiche également les potentiels des fournisseurs et des clients, les coûts potentiels et les coûts marginaux. Un message de validation apparaît lorsque les coûts marginaux sont tous positifs ou nuls.

Pour comparer les méthodes, retourner dans le menu latéral, choisir **Balas-Hammer** et cliquer de nouveau sur **Résoudre le problème**. Sur cet exemple, Balas-Hammer trouve directement un plan de coût 3 000 lors de l'initialisation. Après vérification et optimisation de la base, le coût final reste le même.

### 04 · Graphes et BFS — Visualiser les routes

L'onglet **Graphes et BFS** affiche les graphes initial et optimal côte à côte, ainsi que le nombre d'arêtes et de composantes connexes.

| Élément graphique | Signification |
| --- | --- |
| 🔵 Sommets bleus | Fournisseurs P1, P2, etc. |
| 🟢 Sommets verts | Clients C1, C2, etc. |
| Traits continus | Routes transportant une quantité positive |
| Traits orange discontinus | Arêtes de base de quantité nulle |
| Valeurs sur les arêtes | Quantités transportées |

Dans le problème 1, les routes de quantité positive passent de P1–C1 et P2–C2 à P1–C2 et P2–C1. Les deux routes positives du plan optimal ne suffisent pas à former un arbre sur les quatre sommets : une arête de base de quantité nulle complète la structure.

Le graphe optimal est connexe, sans cycle et comporte $2+2-1=3$ arêtes de base. L'interface permet de vérifier ces propriétés visuellement.

NetworkX est utilisé uniquement pour le dessin des graphes. Notre propre module `graphe.py` réalise le BFS, la détection des cycles et l'analyse de la connexité. L'interface actuelle présente les états initial et optimal ; elle n'anime pas chaque pivot intermédiaire.

### 05 · Complexité — Mesurer et comparer les performances

L'onglet **Complexité** est indépendant du problème choisi dans le menu latéral. Il compare Nord-Ouest et Balas-Hammer sur des problèmes équilibrés générés aléatoirement.

Si le fichier `resultats/mesures.csv` existe, les mesures sont chargées automatiquement. Les graphiques sont générés ou actualisés par l'application lorsque nécessaire. Aucun calcul préalable dans PyCharm n'est requis.

Pour réaliser une petite étude depuis l'application :

1. Ouvrir **Configuration de l'étude expérimentale**.
2. Sélectionner, par exemple, les tailles 10 et 40, puis fixer le nombre d'essais à 5 par taille.
3. Cliquer sur **Lancer ou compléter l'étude**. Les essais déjà présents dans le CSV sont conservés ; seuls les essais manquants parmi ceux demandés sont calculés.
4. À la fin des calculs, consulter les indicateurs, les tableaux de temps moyens et les trois représentations graphiques.

| Représentation | Utilité |
| --- | --- |
| **Nuages de points** | Visualiser les temps CPU mesurés pour chaque méthode et chaque phase de résolution. |
| **Enveloppes supérieures** | Observer les temps maximaux mesurés et estimer leur croissance. |
| **Comparaison** | Comparer les temps totaux de Nord-Ouest et de Balas-Hammer. |

Les graphiques et le fichier CSV peuvent être téléchargés directement depuis l'interface. Le bouton **Actualiser les graphiques** permet de les régénérer sans relancer les mesures.

> **Important :** les grandes matrices peuvent demander beaucoup de temps et de mémoire. Les expériences ne démarrent pas automatiquement à l'ouverture de l'application. Pendant une nouvelle étude, l'interface attend la fin des calculs. Pour une comparaison fiable, ne pas mélanger dans un même CSV des mesures provenant de machines ou de versions d'algorithmes différentes.

### 06 · Traces — Consulter le détail des calculs

L'onglet **Traces** affiche la trace complète de la résolution actuelle. Elle permet de retrouver les étapes intermédiaires qui ne sont pas représentées dans les graphes : initialisation, cycles, potentiels, coûts marginaux, ajustements et résultat final.

Il est possible de télécharger cette trace au format `.txt`. Si le dossier `traces/` contient les fichiers générés, ils sont également accessibles depuis un menu de sélection.

Les traces officielles des 24 problèmes, pour les deux méthodes, peuvent être générées en exécutant `generer_traces.py` depuis PyCharm. L'application permet de les consulter ; elle ne génère pas automatiquement les 48 fichiers officiels.

Pour fermer l'application, arrêter `lancer_app.py` à l'aide du bouton Stop de PyCharm. Fermer uniquement le navigateur ne suffit pas à arrêter le serveur.

---

## Résultats et validation

### Tests du solveur

<div align="center">

| Problèmes validés | Résolutions validées | Échecs |
| :---: | :---: | :---: |
| **24 / 24** | **48 / 48** | **0** |

</div>

Les deux méthodes d'initialisation ont atteint le même coût optimal pour chacun des 24 problèmes fournis. Les plans optimaux peuvent toutefois être différents lorsque plusieurs solutions ont le même coût.

Les tests vérifient le respect des provisions et des commandes, la validité des quantités, la structure de la base, les coûts marginaux et l'égalité des coûts primal et dual. Ils peuvent être relancés depuis PyCharm avec `tests.py`.

### Étude expérimentale de complexité

Notre étude documentée comprend **300 problèmes aléatoires et 600 résolutions**, à raison de 100 essais pour chacune des trois tailles mesurées. Les deux méthodes sont comparées sur les mêmes instances.

| Taille | Nord-Ouest + marche-pied | Balas-Hammer + marche-pied | Rapport NO / BH |
| :---: | ---: | ---: | ---: |
| 10 × 10 | 0,001514 s | 0,000615 s | 2,46× |
| 40 × 40 | 0,289939 s | 0,024917 s | 11,64× |
| 100 × 100 | 14,445158 s | 0,476870 s | 30,29× |

*Temps CPU moyens en secondes. Le rapport est calculé à partir des deux temps moyens.*

Nord-Ouest est plus rapide pour construire le plan initial, mais Balas-Hammer est plus rapide au total sur les instances mesurées. À la taille 100, le temps total moyen est réduit d'environ **96,7 %** avec Balas-Hammer.

<details>
<summary><strong>Voir le graphique de comparaison des performances</strong></summary>

![Comparaison des performances des deux méthodes](graphiques/comparaison.png)

*Graphique des rapports de temps totaux. Une valeur supérieure à 1 indique que Balas-Hammer est plus rapide pour l'instance concernée. La courbe relie les rapports maximaux observés.*

</details>

Le protocole complet prévoit 700 problèmes aléatoires sur sept tailles. Les tailles 400, 1 000, 4 000 et 10 000 n'ont pas été complétées dans l'étude documentée, en raison du coût des calculs. Ces mesures décrivent les performances observées et ne constituent pas une preuve de complexité au pire cas.

Les chiffres ci-dessus correspondent au jeu de 300 mesures utilisé dans l'étude. Le tableau de bord affiche les données réellement présentes dans son fichier CSV, qui peuvent être différentes si l'étude est partielle ou a été complétée depuis.

---

## Structure du projet

```text
.
├── lancer_app.py        # Lanceur de l'application depuis PyCharm
├── app.py               # Interface Streamlit
├── visualisation.py     # Dessin des graphes et matrices colorées
│
├── main.py              # Programme principal en mode console
├── utilitaires.py       # Lecture, validation et affichage des données
├── initialisation.py    # Nord-Ouest et Balas-Hammer
├── graphe.py            # BFS, cycles et connexité
├── marche_pied.py       # Optimisation avec potentiels
│
├── tests.py             # Tests de résolution et d'optimalité
├── generer_traces.py    # Génération des traces officielles
├── complexite.py        # Expériences et mesures CPU
├── graphiques.py        # Analyse et graphiques de complexité
│
├── problemes/           # 24 fichiers de problèmes de transport
├── traces/              # Traces d'exécution générées
├── resultats/           # Mesures expérimentales (mesures.csv)
├── graphiques/          # Trois fichiers PNG générés
└── README.md
```

### Autres modes d'exécution

Le projet peut aussi être utilisé sans l'interface graphique. Dans PyCharm, faire un clic droit sur le fichier souhaité et sélectionner **Run**.

| Fichier | Utilisation |
| --- | --- |
| `main.py` | Résoudre un problème en mode console à partir du menu interactif. |
| `tests.py` | Vérifier les 24 problèmes avec les deux méthodes. |
| `generer_traces.py` | Produire les traces de résolution au format texte. |
| `complexite.py` | Effectuer les expériences indépendamment de Streamlit. Attention aux grandes tailles du protocole par défaut. |
| `graphiques.py` | Produire les graphiques à partir des mesures enregistrées. |

Les autres fichiers Python sont des modules appelés par ces programmes. Il n'est pas nécessaire de les exécuter séparément.

## Technologies et organisation

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![PyCharm](https://img.shields.io/badge/PyCharm-222222?style=flat-square&logo=pycharm&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C?style=flat-square)
![NetworkX](https://img.shields.io/badge/NetworkX-345995?style=flat-square)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat-square&logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=flat-square&logo=numpy&logoColor=white)
![Git](https://img.shields.io/badge/Git-F05032?style=flat-square&logo=git&logoColor=white)

Le travail a été réparti en six parties : gestion des données, initialisation, graphes et BFS, optimisation, intégration et tests, étude de complexité. L'interface graphique vient compléter ces parties sans remplacer les algorithmes développés par l'équipe.

---

<div align="center">

**Transportation Optimization Solver**

EFREI Paris · Recherche opérationnelle · Semestre 5 · 2026–2027

*Des mathématiques à la résolution de problèmes concrets.*

[Retour en haut](#-transportation-optimization-solver)

</div>
