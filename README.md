<div align="center">

# 🚚 Transportation Optimization Solver

### Operations Research · Graph Theory · Mathematical Optimization

**Find the best transportation plan while reducing costs.**

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Tests](https://img.shields.io/badge/Tests-24%2F24_Passed-2EA44F?style=for-the-badge)

![EFREI Paris](https://img.shields.io/badge/EFREI_Paris-2026--2027-003366?style=flat-square)
![Semester](https://img.shields.io/badge/Semester-S5-555555?style=flat-square)
![Team](https://img.shields.io/badge/Team-6_Students-7C3AED?style=flat-square)

[Overview](#overview) · [Algorithms](#algorithms) · [Visual Interface](#visual-interface) · [Getting Started](#getting-started) · [Results](#results) · [Project Structure](#project-structure)

</div>

---

## Overview

This project was developed by six engineering students at **EFREI Paris** as part of the Operations Research course during the 2026–2027 academic year.

The goal is to find the best way to transport goods from several suppliers to several customers while meeting all supply and demand requirements at the lowest possible cost.

Our program solves **balanced transportation problems**, where total supply equals total demand. It builds an initial transportation plan, checks its graph structure and improves the plan until an optimal solution is found.

The project includes a command-line program, an interactive graphical interface, automated tests and a study of algorithm performance.

## Mathematical Model

For a problem with $n$ suppliers and $m$ customers:

| Symbol | Meaning |
| :---: | --- |
| $A$ | Unit transportation costs |
| $B$ | Quantities transported |
| $P$ | Available supply for each supplier |
| $C$ | Required demand for each customer |

The objective is to minimize the total transportation cost:

$$
\min Z = \sum_{i=1}^{n}\sum_{j=1}^{m} a_{ij}b_{ij}
$$

The solution must respect the supply and demand constraints, with no negative transportation quantities:

$$
\sum_{j=1}^{m} b_{ij}=P_i,\qquad
\sum_{i=1}^{n} b_{ij}=C_j,\qquad b_{ij}\geq 0
$$

## Algorithms

### 01 · Northwest Corner

This method creates a feasible starting plan by allocating goods from the top-left corner of the transportation matrix. At each step, it ships as much as possible and moves to the next available supplier or customer.

It is simple and fast, but does not consider transportation costs. The initial plan may therefore need many improvements.

### 02 · Balas-Hammer

This method considers costs from the beginning. It calculates a penalty for each available row and column using the difference between its two lowest costs. It then selects a row or column with the highest penalty and allocates goods to a low-cost route.

Although initialization takes more time, it can produce a better starting plan and reduce the work required during optimization.

### 03 · Graph Theory and BFS

The transportation plan is represented as a bipartite graph. Suppliers and customers are vertices, and basic transportation routes are edges.

Our Breadth-First Search (BFS) implementation detects and reconstructs cycles, identifies connected components and checks whether the graph is connected. Cycles can be removed by adjusting quantities, and zero-quantity basic edges are added when needed to obtain a tree with $n+m-1$ edges.

### 04 · Stepping-Stone Method with Potentials

This method improves the initial plan. It calculates supplier and customer potentials, then uses reduced costs to find routes that may lower the total cost.

The algorithm adds an improving edge, adjusts quantities along the resulting cycle and updates the basis. Degenerate pivots are handled using Bland's rule. The process stops when all reduced costs are non-negative for non-basic routes.

### How the solver works

```mermaid
flowchart TD
    A[Load and validate data] --> B{Initialization method}
    B --> C[Northwest Corner]
    B --> D[Balas-Hammer]
    C --> E[Check and repair the graph]
    D --> E
    E --> F[Calculate potentials and reduced costs]
    F --> G{Optimal solution?}
    G -- No --> H[Add improving edge and adjust cycle]
    H --> E
    G -- Yes --> I[Optimal plan and minimum cost]
    classDef result fill:#DCFCE7,stroke:#15803D,color:#14532D
    class I result
```

---

## Visual Interface

The Streamlit dashboard provides a visual way to explore the same algorithms as the command-line program. It is designed to make the transportation problem easier to understand, without changing the optimization logic.

| View | Description |
| --- | --- |
| 🏠 **Home** | Select a problem and explore its cost matrix, supply and demand. |
| **Solution** | Compare initial and optimal plans, matrix heatmaps, costs and savings. |
| **Graphs & BFS** | Explore bipartite graphs, connected components and basic edges. |
| **Complexity** | View execution times, experimental results and performance charts. |
| **Traces** | Read and download detailed execution logs. |

The graphs show positive transportation quantities with solid edges and zero-quantity basic edges with dashed edges. NetworkX is used only for drawing graphs; the BFS and optimization algorithms are implemented in our own Python modules.

## Getting Started

The project is designed to be opened and executed directly in **PyCharm**.

Open the project folder in PyCharm, select a Python 3 interpreter and make sure the required packages are available. For the graphical interface and charts, the packages are Streamlit, Matplotlib, NetworkX, Pandas and NumPy. They can be installed from PyCharm's **Python Interpreter** settings.

### Run the main program

1. Open `main.py` in PyCharm.
2. Right-click the file and select **Run 'main'**, or use the green Run button.
3. Choose one of the 24 transportation problems and select Northwest Corner or Balas-Hammer.
4. Explore the calculations and the optimal transportation plan in the Run window.

### Run the graphical interface

Create a Python run configuration in PyCharm under **Run → Edit Configurations**. Set it up as follows:

| Configuration field | Value |
| --- | --- |
| Name | Transportation Dashboard |
| Run target | Module name |
| Module name | `streamlit` |
| Parameters | `run app.py` |
| Working directory | Project root folder |
| Python interpreter | Project interpreter |

Save the configuration and select **Transportation Dashboard** from the Run menu. The application opens in your browser at [localhost:8501](http://localhost:8501). Select a problem and method, then click **Résoudre le problème**.

### Other Python files

The following scripts can also be run directly from PyCharm:

| File | Purpose |
| --- | --- |
| `tests.py` | Check all 24 problems with both initialization methods. |
| `generer_traces.py` | Generate the 48 execution traces. Set the group and team numbers in the run configuration if needed. |
| `complexite.py` | Run performance experiments. Smaller sizes and trial counts can be selected in the run configuration. |
| `graphiques.py` | Generate performance charts from existing measurements. |

## Results

### Validation

| Problems passed | Validated solver runs | Failed tests |
| :---: | :---: | :---: |
| **24 / 24** | **48 / 48** | **0** |

Both initialization methods reached the same optimal cost for every supplied problem. The tests verify supply and demand constraints, graph connectivity, non-negative reduced costs and equality of the primal and dual objective values.

For example, on **Problem 1**, Northwest Corner gives an initial cost of 8,000. The stepping-stone method reduces it to 3,000, saving **62.5%**.

### Performance Analysis

We measured CPU execution times for both initialization methods and the optimization process, using the same random problems for a fair comparison.

Our documented experiment includes **300 random problems and 600 solver runs**, with 100 trials for each of the following sizes:

| Matrix size | Northwest Corner + optimization | Balas-Hammer + optimization | Speed ratio (NO/BH) |
| :---: | ---: | ---: | ---: |
| 10 × 10 | 0.001514 s | 0.000615 s | 2.46× |
| 40 × 40 | 0.289939 s | 0.024917 s | 11.64× |
| 100 × 100 | 14.445158 s | 0.476870 s | 30.29× |

*Values are mean CPU times. The speed ratio is the ratio of the two mean times.*

Northwest Corner is faster during initialization, but Balas-Hammer was faster overall on the measured instances. At size 100, it reduced the mean total execution time by approximately **96.7%**.

The required larger sizes (400, 1,000, 4,000 and 10,000) were not completed in this experiment because of the high computation time. The results describe the measured sizes, not a proof of worst-case complexity.

The benchmark saves its results in `resultats/mesures.csv`. The chart script creates six scatter plots, six curves of maximum observed times and a comparison of the two methods.

<details>
<summary><strong>View the performance comparison chart</strong></summary>

<br>

![Performance comparison between Northwest Corner and Balas-Hammer](graphiques/comparaison.png)

*Values above 1 indicate that Balas-Hammer is faster overall. The line connects the maximum measured ratios for each size.*

</details>

### Execution Traces

The 48 text traces record the full resolution of the 24 supplied problems using both initialization methods. They include the initial plans, graph checks, potentials, reduced costs, cycle adjustments and final optimal costs.

---

## Project Structure

```text
.
├── app.py               # Streamlit graphical interface
├── visualisation.py     # Graphs and matrix heatmaps
├── main.py              # Main program and interactive CLI
├── utilitaires.py       # Data loading, validation and display
├── initialisation.py    # Northwest Corner and Balas-Hammer
├── graphe.py            # BFS, cycles and connectivity
├── marche_pied.py       # Stepping-stone optimization
├── tests.py             # Integration and optimality tests
├── generer_traces.py    # Execution trace generation
├── complexite.py        # Random problems and CPU measurements
├── graphiques.py        # Performance chart generation
├── problemes/           # 24 transportation problem files
├── traces/              # Execution traces
├── resultats/           # Experimental measurements
├── graphiques/          # Complexity charts
└── README.md
```

## Technologies & Team

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![PyCharm](https://img.shields.io/badge/PyCharm-222222?style=flat-square&logo=pycharm&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C?style=flat-square)
![NetworkX](https://img.shields.io/badge/NetworkX-345995?style=flat-square)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat-square&logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=flat-square&logo=numpy&logoColor=white)
![Git](https://img.shields.io/badge/Git-F05032?style=flat-square&logo=git&logoColor=white)

The project was organized into six main parts: data management, initialization, graph algorithms, transportation optimization, integration and testing, and complexity analysis. The graphical interface extends the original solver and brings these parts together.

The academic work also includes a complexity report of four pages maximum and an oral presentation.

---

<div align="center">

**EFREI Paris — Operations Research · Semester 5**

Academic Year 2026–2027 · Engineering Student Project

*Mathematics, algorithms and practical optimization.*

</div>
