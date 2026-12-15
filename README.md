<div align="center">

# 🚚 Transportation Optimization Solver

### Recherche opérationnelle · Théorie des graphes · Optimisation

**Du premier plan de transport à la solution optimale, en comprenant chaque étape.**

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Interface-Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![EFREI Paris](https://img.shields.io/badge/EFREI_Paris-2026--2027-003366?style=for-the-badge)

[Présentation](#présentation) · [Démarrage](#démarrage) · [Guide d'utilisation](#guide-dutilisation) · [Algorithmes](#fonctionnement-des-algorithmes) · [Performances](#étude-de-complexité) · [Structure](#structure-du-projet)

</div>

---

## Présentation

Ce projet a été réalisé par six étudiants ingénieurs de l'**EFREI Paris**, dans le cadre du cours de recherche opérationnelle du semestre 5 (2026–2027).

Son objectif est de trouver la répartition des marchandises entre des fournisseurs et des clients qui minimise le coût total du transport, tout en respectant les quantités disponibles et les commandes.

Le solveur construit une proposition initiale avec **Nord-Ouest** ou **Balas-Hammer**, analyse sa structure à l'aide de graphes et du parcours en largeur (BFS), puis l'optimise avec la **méthode du marche-pied avec potentiels**.

Une interface Streamlit complète le programme d'origine pour rendre les résultats plus faciles à explorer : matrices colorées, graphes de transport, comparaison des performances et traces détaillées des calculs. Le solveur reste utilisable indépendamment de cette interface.

### Essayer l'application

Pour découvrir directement le projet, cliquez sur le bouton ci-dessous. L'application hébergée s'ouvre dans votre navigateur, sans installation locale.

[![Ouvrir l'application](https://img.shields.io/badge/Ouvrir_l'application-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://ruph-in-transportation-optimization-solver-app-2sphtr.streamlit.app)

Pour exécuter le code sur votre ordinateur ou réaliser vos propres expériences, suivez les instructions ci-dessous.

## Démarrage

### 1. Préparer le projet en local

Cette étape est nécessaire uniquement pour une utilisation locale.

1. Télécharger le dépôt depuis **Code → Download ZIP** sur GitHub, ou le cloner depuis PyCharm.
2. Si vous avez téléchargé le ZIP, l'extraire, puis ouvrir le dossier du projet dans **PyCharm**.
3. Dans les paramètres de PyCharm, sélectionner un interpréteur Python 3, de préférence dans un environnement virtuel (`.venv`).
4. Installer les dépendances de l'application dans cet interpréteur.

| Bibliothèque | Utilisation |
| --- | --- |
| Streamlit | Interface web interactive |
| Matplotlib | Graphiques et matrices colorées |
| NetworkX | Représentation graphique des réseaux de transport |
| Pandas | Lecture et présentation des tableaux de résultats |
| NumPy | Calculs numériques et traitement des données |

Si le fichier `requirements.txt` est présent, PyCharm permet d'installer les dépendances qu'il déclare. Sinon, elles peuvent être ajoutées depuis **Settings → Project → Python Interpreter** (le chemin peut varier selon la version de PyCharm), en recherchant les cinq bibliothèques ci-dessus.

<details>
<summary>Installation alternative depuis le terminal de PyCharm</summary>

Si vous préférez utiliser le terminal avec l'environnement Python du projet activé :

```bash
python -m pip install -r requirements.txt
```

Si le fichier de dépendances n'est pas disponible :

```bash
python -m pip install streamlit matplotlib networkx pandas numpy
```

</details>

### 2. Choisir son mode d'utilisation

| Mode | Comment démarrer | Pour quoi faire ? |
| --- | --- | --- |
| **Application en ligne** | Bouton de la section [Présentation](#présentation) | Découvrir le projet sans installation |
| **Application locale** | Exécuter [`lancer_app.py`](lancer_app.py) dans PyCharm | Explorer les résultats et réaliser ses propres expériences |
| **Console (CLI)** | Exécuter [`main.py`](main.py) dans PyCharm | Suivre directement les étapes de l'algorithme |

Pour lancer l'interface locale, ouvrir `lancer_app.py`, faire un clic droit et sélectionner **Run 'lancer_app'**. Le serveur démarre et le navigateur s'ouvre normalement sur `localhost:8501` (ou sur le port indiqué dans la console).

Il n'est pas nécessaire d'exécuter `app.py`, `complexite.py` ou `graphiques.py` au préalable. Pour arrêter le serveur local, utiliser le bouton **Stop** de PyCharm.

Pour utiliser uniquement la console, lancer `main.py`, choisir le numéro d'un problème et la méthode d'initialisation, puis suivre les matrices et les calculs affichés dans la console Run. Aucune commande de lancement n'est nécessaire.

---

## Guide d'utilisation

Prenons le **problème 1** parmi les 24 instances fournies. Cet exemple permet de parcourir l'interface dans un ordre logique, depuis les données jusqu'à la vérification du résultat.

### 01 · Accueil — Comprendre le problème

Dans le menu latéral, sélectionner **Problème 1**, choisir **Nord-Ouest**, puis cliquer sur **Résoudre le problème**.

L'onglet **Accueil** présente les données du problème : nombre de fournisseurs, nombre de clients, quantité totale et matrice des coûts unitaires.

| Coût unitaire | Client C1 | Client C2 | Provision |
| :--- | ---: | ---: | ---: |
| Fournisseur P1 | 30 | 20 | 100 |
| Fournisseur P2 | 10 | 50 | 100 |
| **Commande** | **100** | **100** | **200** |

Par exemple, transporter une unité de P1 vers C1 coûte 30. Les fournisseurs disposent de 200 unités et les clients en demandent exactement 200 : le problème est **équilibré**.

### 02 · Résolution — Comparer le plan initial et le plan optimal

Une fois le calcul terminé, ouvrir l'onglet **Résolution**. Les tableaux et les matrices colorées présentent les quantités transportées avant et après l'optimisation, ainsi que les coûts correspondants.

Avec Nord-Ouest, le premier plan est réalisable, mais ne tient pas compte des prix. Le marche-pied réaffecte ensuite les marchandises aux routes moins coûteuses.

| Trajet | Plan initial (unités) | Plan optimal (unités) | Coût unitaire |
| --- | ---: | ---: | ---: |
| P1 → C1 | 100 | 0 | 30 |
| P1 → C2 | 0 | 100 | 20 |
| P2 → C1 | 0 | 100 | 10 |
| P2 → C2 | 100 | 0 | 50 |

<div align="center">

| Coût initial | Coût optimal | Économie | Réduction |
| :---: | :---: | :---: | :---: |
| **8 000** | **3 000** | **5 000** | **62,5 %** |

</div>

Les coûts sont calculés en multipliant chaque quantité par son coût unitaire :

- Avant optimisation : $100\times30 + 100\times50 = 8\,000$.
- Après optimisation : $100\times20 + 100\times10 = 3\,000$.

L'onglet affiche également les **potentiels finaux**, les coûts potentiels et les coûts marginaux. Ces derniers permettent de vérifier l'optimalité : lorsqu'ils sont tous positifs ou nuls pour une base réalisable, aucune amélioration de coût n'est nécessaire.

> **À savoir :** les résultats affichés correspondent à une résolution terminée, et non à une animation des itérations. Pour voir comment le solveur est arrivé à ce résultat, consulter l'onglet **Traces**.

### 03 · Graphes et BFS — Visualiser les routes

Ouvrir l'onglet **Graphes et BFS** pour comparer les graphes initial et optimal et observer le nombre d'arêtes et de composantes connexes.

```mermaid
flowchart LR
    subgraph Initial[Plan initial — Nord-Ouest]
        direction LR
        P1((P1)) ---|100| C1((C1))
        P2((P2)) ---|100| C2((C2))
    end
    subgraph Optimal[Plan optimal — routes positives]
        direction LR
        Q1((P1)) ---|100| D2((C2))
        Q2((P2)) ---|100| D1((C1))
    end
    classDef fournisseur fill:#DBEAFE,stroke:#2563EB,color:#1E3A8A
    classDef client fill:#D1FAE5,stroke:#0D9488,color:#134E4A
    class P1,P2,Q1,Q2 fournisseur
    class C1,C2,D1,D2 client
```

*Schéma explicatif des flux positifs du problème 1, distinct du graphe complet de la base.*

| Élément graphique | Signification |
| --- | --- |
| Sommets bleus | Fournisseurs |
| Sommets verts | Clients |
| Traits continus | Arêtes de quantité positive |
| Traits orange discontinus | Arêtes de base de quantité nulle |
| Valeurs sur les arêtes | Quantités transportées |

Le graphe de transport est **biparti** : une arête relie toujours un fournisseur à un client. Pour calculer les potentiels, le solveur utilise une base formant un arbre, connexe et sans cycle, de $n+m-1$ arêtes.

Dans cet exemple, les deux routes positives sont complétées par une arête de quantité nulle. Elle ne modifie ni les quantités livrées ni le coût total. Lors d'une correction de connexité, les arêtes admissibles sont ajoutées par coût croissant, sans créer de cycle.

NetworkX sert au dessin des graphes ; les parcours BFS, la détection des cycles et la connexité sont traités par le module `graphe.py` du projet.

### 04 · Traces — Suivre les calculs étape par étape

L'onglet **Traces** est le complément essentiel des représentations visuelles. Il affiche la trace textuelle de la résolution effectuée, avec les étapes intermédiaires que les autres onglets ne montrent pas :

- construction de la proposition initiale et calcul de son coût ;
- détection des cycles et correction de la connexité ;
- calcul des potentiels et des coûts marginaux à chaque itération ;
- choix de l'arête améliorante, calcul de $\delta$, ajustement des quantités et suppression des arêtes sortantes ;
- vérification de l'optimalité et affichage du coût final.

Pour le problème 1 avec Nord-Ouest, la trace permet de retrouver le passage du coût **8 000** au coût **3 000**, grâce à un déplacement de 100 unités sur le cycle améliorant.

La trace de la résolution peut être téléchargée au format `.txt`. Les traces précédemment générées sont également consultables si elles sont présentes dans le dossier `traces/`.

### 05 · Comparer avec Balas-Hammer

Revenir au menu latéral, conserver le problème 1, sélectionner **Balas-Hammer** et cliquer de nouveau sur **Résoudre le problème**. Les onglets de résolution, de graphes et de traces permettent alors d'examiner cette nouvelle exécution.

| Méthode d'initialisation | Coût initial | Coût optimal |
| --- | ---: | ---: |
| Nord-Ouest | 8 000 | 3 000 |
| Balas-Hammer | 3 000 | 3 000 |

Balas-Hammer tient compte des coûts et trouve déjà le plan optimal sur cet exemple. Le marche-pied vérifie néanmoins son optimalité. Sur d'autres problèmes, des améliorations supplémentaires peuvent être nécessaires.

### 06 · Complexité — Explorer les performances

L'onglet **Complexité** ne dépend pas du problème sélectionné dans le menu latéral. Il utilise des problèmes de transport aléatoires pour comparer les temps CPU des deux stratégies.

Les mesures existantes sont chargées depuis `resultats/mesures.csv` et les graphiques sont générés ou actualisés automatiquement lorsque nécessaire. Il n'est pas indispensable de relancer les expériences pour consulter les résultats disponibles.

Pour créer ou compléter une petite étude, de préférence **en local** :

1. Ouvrir **Configuration de l'étude expérimentale**.
2. Sélectionner les tailles 10 et 40, par exemple, et demander 5 essais par taille.
3. Cliquer sur **Lancer ou compléter l'étude**. Les essais déjà enregistrés sont conservés ; seuls les essais manquants sont calculés.
4. Attendre la fin des calculs, puis consulter les tableaux et graphiques. Les images et les mesures CSV peuvent être téléchargées.

Le bouton **Actualiser les graphiques** les régénère à partir des mesures disponibles, sans refaire les calculs.

> **Important :** les grandes matrices peuvent demander beaucoup de temps et de mémoire. L'hébergement en ligne dispose de ressources limitées et les fichiers générés sur le serveur ne sont pas nécessairement conservés. Pour une étude fiable, utiliser une même machine et une même version des algorithmes, sans mélanger les mesures locales avec celles du serveur. Conserver un nouveau CSV lorsque l'implémentation change.

---

## Fonctionnement des algorithmes

### Le modèle mathématique

Pour $n$ fournisseurs et $m$ clients, $a_{ij}$ désigne le coût unitaire du trajet entre le fournisseur $i$ et le client $j$, tandis que $b_{ij}$ représente la quantité transportée sur ce trajet.

Le problème consiste à minimiser :

$$
Z=\sum_{i=1}^{n}\sum_{j=1}^{m}a_{ij}b_{ij}
$$

Sous les contraintes :

$$
\sum_{j=1}^{m}b_{ij}=P_i,\qquad
\sum_{i=1}^{n}b_{ij}=C_j,\qquad b_{ij}\geq0
$$

Chaque fournisseur livre sa provision $P_i$, chaque client reçoit sa commande $C_j$ et aucune quantité n'est négative.

### Les étapes de résolution

| Étape | Fonctionnement |
| --- | --- |
| **Nord-Ouest** | Remplit les cases depuis le coin supérieur gauche, en affectant le minimum entre la provision et la commande restantes. |
| **Balas-Hammer** | Calcule les pénalités à partir des deux plus petits coûts disponibles. Choisit une ligne ou colonne de pénalité maximale, puis sa case de coût minimal. |
| **Graphes et BFS** | Construit la liste d'adjacence, explore les sommets, détecte les cycles et identifie les composantes connexes. |
| **Correction de la base** | Élimine les cycles et complète les composantes par des arêtes de quantité nulle jusqu'à obtenir un arbre. |
| **Marche-pied avec potentiels** | Calcule les coûts marginaux, ajoute une arête améliorante et ajuste les quantités sur le cycle créé, jusqu'à l'optimalité. |

```mermaid
flowchart TD
    A[Lecture du problème] --> B{Méthode initiale}
    B --> C[Nord-Ouest]
    B --> D[Balas-Hammer]
    C --> E[Correction de la base : cycles et connexité]
    D --> E
    E --> F[Potentiels et coûts marginaux]
    F --> G{Tous les coûts marginaux non négatifs ?}
    G -- Non --> H[Arête améliorante et ajustement sur le cycle]
    H --> E
    G -- Oui --> I[Plan optimal et coût minimum]
    classDef final fill:#DCFCE7,stroke:#15803D,color:#14532D
    class I final
```

Dans la convention académique, les potentiels vérifient $u_i-v_j=a_{ij}$ sur les arêtes de base. On calcule alors le coût potentiel $u_i-v_j$ et le coût marginal $r_{ij}=a_{ij}-(u_i-v_j)$. Une convention équivalente, utilisée dans des versions antérieures du solveur, emploie la somme des potentiels en inversant le signe des potentiels clients.

Si un coût marginal est négatif, le solveur peut introduire l'arête correspondante dans la base. Il alterne les signes sur le cycle et choisit la plus grande quantité admissible $\delta$, égale au minimum des quantités sur les cases de signe moins. Un pivot de quantité nulle modifie la base sans changer le plan ni son coût ; une gestion spécifique des pivots dégénérés limite le risque de bouclage.

---

## Étude de complexité

Le protocole compare les deux initialisations sur les mêmes problèmes équilibrés générés aléatoirement. Quatre temps CPU sont mesurés : les deux initialisations ($\theta_{NO}$ et $\theta_{BH}$), puis le marche-pied après chacune ($t_{NO}$ et $t_{BH}$).

| Graphique | Interprétation |
| --- | --- |
| Nuages de points | Dispersion des temps selon la taille des problèmes |
| Enveloppes supérieures | Maximums observés pour chaque taille |
| Comparaison | Rapport entre les temps totaux des deux stratégies |

Le rapport de comparaison est :

$$
R=\frac{\theta_{NO}+t_{NO}}{\theta_{BH}+t_{BH}}
$$

Si $R>1$, Balas-Hammer suivi du marche-pied est plus rapide pour l'instance concernée. Si $R<1$, Nord-Ouest suivi du marche-pied est plus rapide.

<details>
<summary><strong>Résultats d'une étude expérimentale antérieure (300 problèmes)</strong></summary>

| Taille | Temps total moyen NO | Temps total moyen BH | Rapport des moyennes |
| ---: | ---: | ---: | ---: |
| 10 × 10 | 0,001514 s | 0,000615 s | 2,46× |
| 40 × 40 | 0,289939 s | 0,024917 s | 11,64× |
| 100 × 100 | 14,445158 s | 0,476870 s | 30,29× |

Sur cet échantillon de 300 instances (600 résolutions), Nord-Ouest est plus rapide à l'initialisation, mais Balas-Hammer est globalement plus rapide. Pour la taille 100, le temps total moyen est réduit d'environ 96,7 %.

Ces chiffres sont issus d'une version antérieure du solveur et ne constituent pas une mesure de la version actuelle. Le tableau de bord présente les données réellement disponibles dans son CSV.

</details>

Le protocole académique prévoit 100 réalisations pour chacune des sept tailles 10, 40, 100, 400, 1 000, 4 000 et 10 000. L'étude historique ci-dessus est partielle ; les maximums mesurés donnent une indication expérimentale et non une preuve de complexité théorique au pire cas.

## Validation

Le solveur a été validé sur les 24 problèmes fournis avec les deux méthodes d'initialisation lors des tests précédents, soit 48 résolutions réussies. Les deux méthodes atteignent le même coût optimal, même si plusieurs plans optimaux peuvent exister.

Les tests contrôlent notamment les provisions et les commandes, les quantités non négatives, la structure de la base, les coûts marginaux et la cohérence du coût optimal avec les potentiels.

Pour vérifier la version que vous utilisez, exécuter [`tests.py`](tests.py) depuis PyCharm. Il est recommandé de relancer les tests après toute modification des algorithmes.

## Structure du projet

```text
.
├── lancer_app.py         # Démarrage de l'interface locale
├── app.py                # Interface Streamlit
├── visualisation.py      # Graphes et matrices colorées
│
├── main.py               # Programme principal en mode console
├── utilitaires.py        # Lecture, validation, affichage et coût total
├── initialisation.py     # Nord-Ouest et Balas-Hammer
├── graphe.py             # BFS, cycles et connexité
├── marche_pied.py        # Optimisation avec potentiels
│
├── tests.py              # Tests du solveur
├── generer_traces.py     # Génération des traces texte
├── complexite.py         # Expériences et mesures CPU
├── graphiques.py         # Graphiques de performance
│
├── problemes/            # 24 problèmes de transport (.txt)
├── traces/               # Traces d'exécution (.txt)
├── resultats/            # Mesures expérimentales (.csv)
├── graphiques/           # Graphiques générés (.png)
└── README.md
```

### Exécutions indépendantes dans PyCharm

| Fichier | Quand l'utiliser ? |
| --- | --- |
| `lancer_app.py` | Pour démarrer le tableau de bord local. |
| `main.py` | Pour résoudre un problème et suivre les calculs dans la console. |
| `tests.py` | Pour vérifier les 24 problèmes avec les deux méthodes. |
| `generer_traces.py` | Pour produire les 48 traces des deux méthodes, indépendamment de l'interface. |
| `complexite.py` | Pour réaliser une étude expérimentale en dehors de Streamlit. Vérifier les tailles et le nombre d'essais avant le lancement. |
| `graphiques.py` | Pour générer les graphiques à partir d'un CSV de mesures existant. |

Les autres fichiers sont des modules appelés automatiquement par ces programmes. Les dossiers de résultats et de traces peuvent être créés lors des exécutions. L'application permet de consulter les traces ; elle ne génère pas automatiquement les 48 fichiers de l'étude académique.

## Technologies et organisation

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![PyCharm](https://img.shields.io/badge/PyCharm-222222?style=flat-square&logo=pycharm&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C?style=flat-square)
![NetworkX](https://img.shields.io/badge/NetworkX-345995?style=flat-square)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat-square&logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=flat-square&logo=numpy&logoColor=white)
![Git](https://img.shields.io/badge/Git-F05032?style=flat-square&logo=git&logoColor=white)

Le projet académique couvre la gestion des données, l'initialisation, la théorie des graphes, l'optimisation, les tests et l'étude de complexité. L'interface web est une extension du projet, qui rend ces algorithmes accessibles et facilite l'interprétation de leurs résultats.

---

<div align="center">

**Transportation Optimization Solver**

EFREI Paris · Recherche opérationnelle · Semestre 5 · 2026–2027

*Des mathématiques à la résolution de problèmes concrets.*

[Retour en haut](#-transportation-optimization-solver)

</div>
