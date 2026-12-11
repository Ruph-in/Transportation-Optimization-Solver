
# 🚚 Operations Research Project — Transportation Problem

![Python](https://img.shields.io/badge/Language-Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![EFREI](https://img.shields.io/badge/School-EFREI_Paris-003366?style=for-the-badge)
![Semester](https://img.shields.io/badge/Semester-S5-orange?style=for-the-badge)
![Academic Year](https://img.shields.io/badge/Academic_Year-2026--2027-blue?style=for-the-badge)
![Team](https://img.shields.io/badge/Team-6_Members-purple?style=for-the-badge)
![Algorithms](https://img.shields.io/badge/Field-Operations_Research-green?style=for-the-badge)

## 📌 Project Overview

This project was developed as part of the Operations Research
course at EFREI Paris during the 2026–2027 academic year.

The main objective is to solve balanced transportation problems
by determining the optimal distribution of goods between
suppliers and customers while minimizing total transportation
costs.

The project combines mathematical optimization, graph theory,
algorithm implementation and computational complexity analysis.

## 🎯 Objectives

- Solve balanced transportation problems.
- Generate feasible initial transportation solutions.
- Minimize the total transportation cost.
- Represent transportation solutions using bipartite graphs.
- Detect cycles and connected components using BFS.
- Handle degenerate transportation solutions.
- Implement the stepping-stone method with potentials.
- Compare algorithm performance through complexity analysis.
- Test the algorithms on 24 transportation problems.

## 🧮 Mathematical Model

Let:

- `n` be the number of suppliers.
- `m` be the number of customers.
- `A[i][j]` be the unit transportation cost.
- `B[i][j]` be the quantity transported.
- `P[i]` be the supply of supplier i.
- `C[j]` be the demand of customer j.

The objective is to minimize:

$$
Z = \sum_{i=1}^{n}\sum_{j=1}^{m} a_{ij}b_{ij}
$$

Subject to the supply constraints:

$$
\sum_{j=1}^{m} b_{ij} = P_i
$$

And the demand constraints:

$$
\sum_{i=1}^{n} b_{ij} = C_j
$$

With:

$$
b_{ij} \geq 0
$$

The project focuses exclusively on balanced transportation
problems:

$$
\sum_{i=1}^{n} P_i = \sum_{j=1}^{m} C_j
$$

## ⚙️ Algorithms

### 1. Northwest Corner Method

Generates an initial feasible transportation solution
by allocating quantities starting from the upper-left
corner of the transportation matrix.

This method prioritizes simplicity and does not consider
transportation costs during allocation.

### 2. Balas-Hammer Method

Generates an initial feasible solution by calculating
penalties based on the differences between the two
lowest available transportation costs in each row
and column.

The algorithm aims to produce a lower-cost initial
solution.

### 3. Graph Theory and Breadth-First Search (BFS)

Transportation solutions are represented as undirected
bipartite graphs connecting suppliers and customers.

The graph module includes:

- Bipartite graph construction.
- Breadth-First Search (BFS).
- Cycle detection and reconstruction.
- Connected component identification.
- Connectivity verification.
- Graph completion without creating cycles.
- Management of zero-quantity basic edges.

### 4. Stepping-Stone Method with Potentials

Improves the initial transportation solution until
an optimal solution is reached.

The optimization process includes:

- Cycle detection.
- Transportation adjustment along cycles.
- Potential calculation.
- Reduced cost calculation.
- Selection of improving edges.
- Degeneracy management.
- Optimality verification.

## 🔄 Project Workflow

```mermaid
flowchart TD
    A[Read Transportation Problem] --> B{Initialization Method}

    B --> C[Northwest Corner]
    B --> D[Balas-Hammer]

    C --> E[Initial Transportation Solution]
    D --> E

    E --> F[Graph Construction]
    F --> G[Cycle and Connectivity Checks]

    G --> H{Is the Graph a Tree?}

    H -- No --> I[Correct the Graph]
    I --> G

    H -- Yes --> J[Calculate Potentials]
    J --> K[Calculate Reduced Costs]
    K --> L{Optimal Solution?}

    L -- No --> M[Select Improving Edge]
    M --> N[Adjust Transportation on Cycle]
    N --> G

    L -- Yes --> O[Display Optimal Solution]
    O --> P[Display Minimum Total Cost]
```

## 📂 Project Structure

```text
Operations-Research/
│
├── main.py
├── utilitaires.py
├── initialisation.py
├── graphe.py
├── marche_pied.py
├── tests.py
├── test_graphe.py
├── generer_traces.py
├── complexite.py
├── graphiques.py
│
├── problemes/
│   └── Transportation problem files
│
├── traces/
│   └── Execution trace files
│
├── resultats/
│   └── Performance measurement results
│
├── graphiques/
│   └── Complexity analysis charts
│
├── rapport.pdf
├── presentation.pptx
└── README.md
```

## 🛠️ Technologies and Tools

- Python 3
- Matplotlib for data visualization
- Python Collections for BFS implementation
- Python Time module for performance measurements
- Git for version control
- GitHub for team collaboration
- Markdown for project documentation

## 🚀 Getting Started

### Prerequisites

Make sure Python 3 is installed on your computer.

```bash
python --version
```

Install Matplotlib for complexity analysis:

```bash
pip install matplotlib
```

### Run the main program

```bash
python main.py
```

The program is designed to allow the user to:

1. Select a transportation problem.
2. Choose an initialization method.
3. Display the initial transportation solution.
4. Execute the optimization algorithm.
5. Display intermediate calculations.
6. Obtain the optimal transportation plan and its total cost.

## 🧪 Testing

The project is designed to test 24 transportation problems
using both initialization methods:

- Northwest Corner.
- Balas-Hammer.

This produces a total of 48 execution traces.

### Run the graph module tests

```bash
python test_graphe.py
```

The graph tests cover:

- Graph construction.
- BFS traversal.
- Cycle reconstruction.
- Cycle detection.
- Acyclic graphs.
- Connected components.
- Connected graphs.
- Disconnected graphs.
- Isolated vertices.
- Graph completion.

## 📊 Computational Complexity Analysis

The performance of both initialization methods is
evaluated using randomly generated balanced
transportation problems.

### Matrix sizes

The required matrix sizes are:

```text
10
40
100
400
1000
4000
10000
```

The experimental protocol requires 100 randomly
generated problems for each matrix size.

### Performance measurements

The following execution times are measured:

- Northwest Corner initialization.
- Balas-Hammer initialization.
- Optimization starting from Northwest Corner.
- Optimization starting from Balas-Hammer.
- Total execution time using Northwest Corner.
- Total execution time using Balas-Hammer.

The results are analyzed using scatter plots, maximum
observed execution times and performance ratios.

The objective is to compare both approaches and estimate
their empirical computational complexity.

## 👥 Team Organization

### Member 1 — Data Management and Utilities

- Transportation problem files.
- Data reading and validation.
- Matrix display.
- Total transportation cost calculation.

**Files:** `utilitaires.py`, `problemes/`

### Member 2 — Initialization Algorithms

- Northwest Corner method.
- Balas-Hammer method.
- Penalty calculation.
- Initial transportation solutions.

**File:** `initialisation.py`

### Member 3 — Graph Theory and BFS

- Bipartite graph construction.
- Breadth-First Search.
- Cycle detection and reconstruction.
- Connected components.
- Connectivity verification.
- Graph completion.
- Graph unit testing.

**Files:** `graphe.py`, `test_graphe.py`

### Member 4 — Transportation Optimization

- Transportation adjustment along cycles.
- Potential calculation.
- Reduced cost calculation.
- Improving edge selection.
- Stepping-stone optimization.

**File:** `marche_pied.py`

### Member 5 — Integration and Testing

- Main program.
- Module integration.
- Interactive menu.
- Automated testing.
- Execution trace generation.

**Files:** `main.py`, `tests.py`,
`generer_traces.py`, `traces/`

### Member 6 — Complexity Analysis

- Random problem generation.
- Execution time measurements.
- Performance comparison.
- Chart generation.
- Complexity analysis report.

**Files:** `complexite.py`, `graphiques.py`,
`resultats/`, `graphiques/`, `rapport.pdf`

## 📋 Project Deliverables

- Python source code.
- 24 transportation problem files.
- 48 execution trace files.
- Complexity analysis charts.
- Complexity report (maximum 4 pages).
- Oral presentation slides.

## 🎓 Academic Information

- **Institution:** EFREI Paris
- **Department:** Mathematics
- **Course:** Operations Research
- **Semester:** S5
- **Academic Year:** 2026–2027
- **Team Size:** 6 students
- **Programming Language:** Python
- **Submission Deadline:** December 12, 2026

## 🤝 Contributors

Developed collaboratively by a team of six engineering
students at EFREI Paris.

## 📖 References

- EFREI Paris — Operations Research Project Guidelines.
- Operations Research course materials.
- Graph theory and transportation optimization methods.
- Python official documentation.

---

<p align="center">
    <strong>EFREI Paris — Operations Research Project</strong>
    <br>
    Academic Year 2026–2027
    <br>
    Mathematics • Algorithms • Optimization
</p>
