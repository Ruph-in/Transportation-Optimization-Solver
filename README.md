<div align="center">

# 🚚 Transportation Optimization Solver

**Find the best transport plan. Reduce costs. Understand the algorithms.**

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=flat-square&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)
![Tests](https://img.shields.io/badge/Tests-24%2F24_passed-2EA44F?style=flat-square)
![EFREI](https://img.shields.io/badge/EFREI_Paris-2026--2027-003366?style=flat-square)

[Overview](#overview) · [Getting Started](#getting-started) · [Algorithms](#algorithms) · [Results](#results) · [Project Structure](#project-structure)

</div>

---

## Overview

A Python project developed by six engineering students at **EFREI Paris** for the Operations Research course (S5).

The goal is to find the lowest-cost way to transport goods from suppliers to customers while meeting all supply and demand requirements. The project focuses on balanced transportation problems, where total supply equals total demand.

### Key features

- Two initialization methods: Northwest Corner and Balas-Hammer.
- Graph analysis with BFS, cycle detection and connectivity checks.
- Stepping-stone optimization with potentials and degeneracy handling.
- Interactive web dashboard and command-line interface (CLI).
- Automated tests, execution traces and performance analysis.

## Getting Started

Run the following commands from the project root. Python 3 is required.

```bash
python -m pip install streamlit matplotlib networkx pandas numpy
```

### 🖥️ Web dashboard

```bash
python -m streamlit run app.py
```

Open [localhost:8501](http://localhost:8501) in your browser. Select a problem, choose an initialization method and click **Resolve** ("Résoudre le problème").

| View | What you can explore |
| --- | --- |
| Home | Problem data, supply, demand and unit costs |
| Solution | Initial and optimal plans, heatmaps, costs and savings |
| Graphs & BFS | Bipartite graphs, connected components and basic edges |
| Complexity | CPU times and performance charts |
| Traces | Execution logs and downloads |

### 💻 Command-line interface

```bash
python main.py
```

The CLI uses the same solver and displays each step of the optimization.

## Algorithms

| Method | Purpose |
| --- | --- |
| Northwest Corner | Builds a feasible starting plan without using costs. |
| Balas-Hammer | Uses cost penalties to build a better starting plan when possible. |
| Breadth-First Search (BFS) | Finds cycles and connected components in the transport graph. |
| Stepping-Stone with potentials | Improves the plan until the minimum cost is reached. |

The objective is to minimize the total transportation cost:

$$
\min Z = \sum_{i=1}^{n}\sum_{j=1}^{m} a_{ij}b_{ij}
$$

Here, $a_{ij}$ is the unit cost and $b_{ij}$ is the quantity shipped from supplier $i$ to customer $j$.

```mermaid
flowchart TD
    A[Load and validate problem] --> B{Choose method}
    B --> C[Northwest Corner]
    B --> D[Balas-Hammer]
    C --> E[Check and repair transport graph]
    D --> E
    E --> F[Compute potentials and reduced costs]
    F --> G{Optimal plan?}
    G -- No --> H[Adjust quantities along a cycle]
    H --> E
    G -- Yes --> I[Display optimal plan and cost]
```

The main algorithms are implemented in Python. NetworkX is used only to draw graphs, not to replace our BFS implementation.

## Results

### Testing

| Problems passed | Validated runs | Failed tests |
| :---: | :---: | :---: |
| **24/24** | **48/48** | **0** |

Both initialization methods reached the same optimal cost for all 24 supplied problems. The tests check supply and demand, graph structure, reduced costs and optimality.

```bash
python tests.py
```

**Example — Problem 1 (Northwest Corner)**

| Initial cost | Optimal cost | Cost reduction |
| ---: | ---: | ---: |
| 8,000 | 3,000 | **62.5%** |

### 📊 Performance analysis

Our recorded benchmark includes 300 random problems: 100 trials for each size (10, 40 and 100), with both methods tested on the same inputs.

Balas-Hammer took longer to initialize but was faster overall on these measured instances. Larger sizes in the required protocol were limited by the high computation time of the current solver.

```bash
python complexite.py --tailles 10 40 100 --essais 100
python graphiques.py
```

Measurements are saved in `resultats/mesures.csv`. The experiment can be resumed after an interruption. The charts show execution times, maximum observed times and performance ratios.

### Execution traces

```bash
python generer_traces.py 3 2
```

Replace `3 2` with your group and team numbers if needed. This generates 48 text files: one trace per problem and initialization method.

## Project Structure

```text
.
├── app.py               # Streamlit dashboard
├── visualisation.py     # Graphs and matrix heatmaps
├── main.py              # Command-line interface
├── utilitaires.py       # Data and utility functions
├── initialisation.py    # Northwest Corner and Balas-Hammer
├── graphe.py            # BFS, cycles and connectivity
├── marche_pied.py       # Transportation optimization
├── tests.py             # Integration tests
├── generer_traces.py    # Execution logs
├── complexite.py        # CPU benchmarks
├── graphiques.py        # Performance charts
├── problemes/          # 24 input files
├── traces/             # Generated execution traces
├── resultats/          # Benchmark data
├── graphiques/         # Generated charts
└── README.md
```

## Technologies & Team

**Python · Streamlit · Matplotlib · NetworkX · Pandas · NumPy · Git**

Six students, six main areas: data management, initialization, graph algorithms, optimization, testing and complexity analysis. The graphical interface extends the original solver.

---

<div align="center">

**EFREI Paris · Operations Research · S5**  
Academic Year 2026–2027

*Mathematics, algorithms and practical optimization.*

</div>
