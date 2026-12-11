
<div align="center">

# Transportation Optimization Solver

### Operations Research · Mathematical Optimization · Graph Theory

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![EFREI](https://img.shields.io/badge/School-EFREI_Paris-003366?style=for-the-badge)
![Semester](https://img.shields.io/badge/Semester-S5-orange?style=for-the-badge)
![Academic Year](https://img.shields.io/badge/Academic_Year-2026--2027-blue?style=for-the-badge)

![Tests](https://img.shields.io/badge/Integration_Tests-24%2F24_Passed-brightgreen?style=for-the-badge)
![Resolutions](https://img.shields.io/badge/Validated_Resolutions-48%2F48-brightgreen?style=for-the-badge)
![Team](https://img.shields.io/badge/Team-6_Members-purple?style=for-the-badge)
![Matplotlib](https://img.shields.io/badge/Visualization-Matplotlib-11557C?style=for-the-badge)

*A Python-based solver for balanced transportation problems,
combining mathematical optimization, graph algorithms
and computational performance analysis.*

</div>

---

## 📑 Table of Contents

- [Project Overview](#-project-overview)
- [Key Features](#-key-features)
- [Mathematical Model](#-mathematical-model)
- [Algorithms](#-algorithms)
- [Project Workflow](#-project-workflow)
- [Project Structure](#-project-structure)
- [Getting Started](#-getting-started)
- [Testing and Validation](#-testing-and-validation)
- [Optimization Results](#-optimization-results)
- [Execution Traces](#-execution-traces)
- [Computational Complexity](#-computational-complexity)
- [Technologies and Tools](#-technologies-and-tools)
- [Team Organization](#-team-organization)
- [Project Status](#-project-status)
- [Academic Information](#-academic-information)

---

## 📌 Project Overview

This project was developed as part of the Operations Research
course at EFREI Paris during the 2026–2027 academic year.

Its main objective is to solve balanced transportation problems
by determining the optimal distribution of goods between suppliers
and customers while minimizing total transportation costs and
satisfying supply and demand constraints.

The solver combines two initialization strategies, graph-based
analysis and an iterative optimization algorithm based on the
stepping-stone method with potentials.

A dedicated experimental framework evaluates the computational
performance of both initialization strategies on randomly
generated transportation problems.

The implementation is modular and designed to provide detailed,
readable execution traces for educational and analytical purposes.

---

## ✨ Key Features

- Reading and validation of transportation problem files.
- Automatic verification of supply and demand balance.
- Northwest Corner initialization method.
- Balas-Hammer initialization method.
- Penalty calculation and deterministic edge selection.
- Bipartite graph representation.
- Breadth-First Search (BFS).
- Cycle detection and reconstruction.
- Connected component identification.
- Graph completion using zero-quantity basic edges.
- Transportation adjustment along cycles.
- Stepping-stone optimization with potentials.
- Reduced cost calculation and optimality verification.
- Degenerate pivot management using Bland's rule.
- Automatically aligned console tables.
- Interactive command-line interface.
- Automated integration tests.
- Automated execution trace generation.
- Random balanced transportation problem generation.
- CPU execution time measurements.
- CSV-based experimental data storage.
- Resumable complexity experiments.
- Performance visualization using Matplotlib.

---

## 🧮 Mathematical Model

Let:

| Symbol | Description |
|--------|-------------|
| n | Number of suppliers |
| m | Number of customers |
| A | Unit transportation cost matrix |
| B | Transportation quantity matrix |
| P | Supply vector |
| C | Demand vector |

### Objective Function

The goal is to minimize the total transportation cost:

$$
\min Z = \sum_{i=1}^{n}\sum_{j=1}^{m} a_{ij}b_{ij}
$$

### Supply Constraints

$$
\sum_{j=1}^{m} b_{ij} = P_i
\qquad \forall i \in \{1,\ldots,n\}
$$

### Demand Constraints

$$
\sum_{i=1}^{n} b_{ij} = C_j
\qquad \forall j \in \{1,\ldots,m\}
$$

### Non-negativity Constraints

$$
b_{ij} \geq 0
$$

### Balanced Transportation Condition

The project focuses exclusively on balanced problems:

$$
\sum_{i=1}^{n} P_i = \sum_{j=1}^{m} C_j
$$

---

## ⚙️ Algorithms

### 1. Northwest Corner Method

The Northwest Corner method generates an initial feasible
transportation solution by allocating quantities starting
from the upper-left corner of the transportation matrix.

At each iteration, the allocated quantity is:

$$
b_{ij} = \min(P_i^{remaining}, C_j^{remaining})
$$

The method is simple and computationally efficient, but
does not consider transportation costs during initialization.

**Implementation:** `initialisation.py`

### 2. Balas-Hammer Method

The Balas-Hammer method generates a cost-oriented initial
transportation solution by calculating penalties for each
available row and column.

A penalty corresponds to the difference between the two
lowest available transportation costs:

$$
\Delta = c_{second\ minimum} - c_{minimum}
$$

The algorithm selects a row or column with the highest
penalty and allocates the maximum feasible quantity to
its least expensive available edge.

When several candidates have the same penalty, the
implementation prioritizes:

1. The lowest unit transportation cost.
2. The highest transportable quantity.
3. The smallest matrix indices.

This deterministic selection strategy improves reproducibility.

**Implementation:** `initialisation.py`

### 3. Graph Theory and Breadth-First Search

A transportation solution is represented as an undirected
bipartite graph:

$$
G = (V,E)
$$

Where:

- Supplier vertices represent available resources.
- Customer vertices represent transportation demands.
- Basic edges represent the transportation basis.

The graph module implements:

- Adjacency list construction.
- Breadth-First Search using a FIFO queue.
- Parent tracking.
- Cycle detection and reconstruction.
- Connected component identification.
- Connectivity verification.
- Graph completion without introducing cycles.

A transportation basis must form a spanning tree containing:

$$
|E| = n+m-1
$$

Zero-quantity basic edges are stored separately from
non-basic cells to preserve the structure of the basis.

Disconnected acyclic graphs are completed by adding
eligible edges in increasing order of transportation cost.

**Implementation:** `graphe.py`

### 4. Stepping-Stone Method with Potentials

The stepping-stone method iteratively improves an initial
feasible transportation solution.

The algorithm first ensures that the transportation basis
forms a connected and acyclic graph.

For every basic edge, the supplier and customer potentials
satisfy:

$$
u_i + v_j = a_{ij}
$$

One potential is initialized arbitrarily:

$$
u_1 = 0
$$

The remaining potentials are calculated through graph traversal.

#### Potential Costs

$$
p_{ij} = u_i + v_j
$$

#### Reduced Costs

$$
r_{ij} = a_{ij} - u_i - v_j
$$

A negative reduced cost indicates an improving non-basic edge.

The selected edge is introduced into the basis, creating
a unique cycle. Transportation quantities are adjusted
by alternating positive and negative signs along this cycle.

The maximum feasible adjustment is:

$$
\delta = \min_{(i,j)\in E^{-}} b_{ij}
$$

The process continues until every non-basic reduced cost
is non-negative:

$$
r_{ij} \geq 0
$$

At this stage, the feasible transportation solution is optimal.

#### Degenerate Pivot Management

When:

$$
\delta = 0
$$

The algorithm activates Bland's rule to prevent cycling
between degenerate bases.

This allows the basis to change without modifying the
transportation quantities or increasing the objective value.

**Implementation:** `marche_pied.py`

---

## 🔄 Project Workflow

```mermaid
flowchart TD
    A["Read transportation problem"] --> B["Validate supply and demand"]
    B --> C{"Initialization method"}

    C --> D["Northwest Corner"]
    C --> E["Balas-Hammer"]

    D --> F["Initial transportation solution"]
    E --> F

    F --> G["Construct bipartite graph"]

    G --> H{"Cycle detected?"}
    H -- Yes --> I["Adjust quantities and remove cycle edges"]
    I --> H

    H -- No --> J{"Connected graph?"}
    J -- No --> K["Add zero-quantity basic edges"]
    K --> L["Spanning tree"]
    J -- Yes --> L

    L --> M["Calculate vertex potentials"]
    M --> N["Calculate reduced costs"]
    N --> O{"Negative reduced cost?"}

    O -- No --> P["Optimal transportation solution"]
    O -- Yes --> Q["Select improving edge"]

    Q --> R["Create and detect cycle"]
    R --> S["Calculate delta"]
    S --> T["Update transportation quantities"]
    T --> U["Remove leaving edge"]

    U --> V{"Degenerate pivot?"}
    V -- Yes --> W["Activate Bland's rule"]
    W --> G
    V -- No --> G

    P --> X["Display minimum transportation cost"]
```

---

## 📂 Project Structure

```text
transportation-optimization/
│
├── utilitaires.py
├── initialisation.py
├── graphe.py
├── marche_pied.py
├── main.py
├── tests.py
├── generer_traces.py
├── complexite.py
├── graphiques.py
│
├── problemes/
│   ├── probleme1.txt
│   ├── probleme2.txt
│   ├── ...
│   └── probleme24.txt
│
├── traces/
│   └── 48 execution trace files
│
├── resultats/
│   └── mesures.csv
│
├── graphiques/
│   ├── nuages_points.png
│   ├── enveloppes_superieures.png
│   └── comparaison.png
│
├── rapport.pdf
├── presentation.pptx
└── README.md
```

### Module Responsibilities

| Module | Responsibility |
|--------|----------------|
| `utilitaires.py` | Data loading, validation, matrix formatting and cost calculation |
| `initialisation.py` | Northwest Corner and Balas-Hammer algorithms |
| `graphe.py` | Graph construction, BFS, cycles and connectivity |
| `marche_pied.py` | Potentials, reduced costs and transportation optimization |
| `main.py` | Interactive interface and program orchestration |
| `tests.py` | Automated integration and optimality tests |
| `generer_traces.py` | Execution trace generation |
| `complexite.py` | Random problem generation and CPU benchmarking |
| `graphiques.py` | Experimental data analysis and visualization |

The output directories and their contents are generated
during execution.

---

## 🚀 Getting Started

### Prerequisites

- Python 3
- Matplotlib for performance visualization

The transportation solver itself uses only the Python
standard library.

### Install Dependencies

```bash
python --version
python -m pip install matplotlib
```

### Run the Transportation Solver

```bash
python main.py
```

The interactive menu allows users to:

1. Select one of the 24 transportation problems.
2. Choose Northwest Corner or Balas-Hammer.
3. Display the initial transportation solution.
4. Execute the stepping-stone optimization.
5. Inspect intermediate matrices and graph operations.
6. Obtain the optimal transportation plan.
7. Display the initial cost, optimal cost and savings.

### Input File Format

Each transportation problem is stored in a text file
using the following structure:

```text
n m
a11 a12 ... a1m P1
a21 a22 ... a2m P2
...
an1 an2 ... anm Pn
C1  C2  ... Cm
```

For example, `problemes/probleme1.txt`:

```text
2 2
30 20 100
10 50 100
100 100
```

### Programmatic Usage

The solver can also be used directly from another Python script.

```python
from utilitaires import charger_probleme, cout_total
from initialisation import nord_ouest
from marche_pied import marche_pied

A, P, C = charger_probleme(1)

B, base = nord_ouest(A, P, C, verbose=False)

B, base = marche_pied(A, B, base, verbose=False)

print("Optimal transportation cost:", cout_total(A, B))
```

Expected output:

```text
Optimal transportation cost: 3000
```

---

## 🧪 Testing and Validation

The project has successfully passed integration tests
on all 24 transportation problems provided in the
academic project guidelines.

Each problem was solved using both initialization methods,
resulting in 48 validated optimization runs.

### Test Results

| Metric | Result |
|--------|-------:|
| Transportation problems | 24 |
| Initialization methods | 2 |
| Validated resolutions | 48/48 |
| Passed integration tests | 24/24 |
| Failed integration tests | 0 |
| Success rate | 100% |

### Run the Complete Test Suite

```bash
python tests.py
```

### Validation Criteria

The automated test suite verifies:

- Supply constraints.
- Demand constraints.
- Non-negative transportation quantities.
- Absence of positive quantities outside the basis.
- Correct number of basic edges.
- Graph connectivity.
- Graph acyclicity.
- Consistency of vertex potentials.
- Non-negative reduced costs at optimality.
- Equality between primal and dual objective values.
- Equality of optimal costs obtained by both methods.

### Primal-Dual Optimality Verification

The primal objective is:

$$
Z_P = \sum_{i=1}^{n}\sum_{j=1}^{m} a_{ij}b_{ij}
$$

The dual objective is:

$$
Z_D = \sum_{i=1}^{n} P_i u_i
+ \sum_{j=1}^{m} C_j v_j
$$

The test suite verifies:

$$
Z_P = Z_D
$$

Together with primal and dual feasibility, this equality
provides an optimality certificate for the computed solution.

The successful tests validate the supplied problem instances,
but do not constitute exhaustive testing of every possible input.

---

## 📈 Optimization Results

The following results were obtained during the successful
execution of the complete integration test suite.

| Problem | Northwest Corner + Optimization | Balas-Hammer + Optimization | Status |
|:-------:|--------------------------------:|----------------------------:|:------:|
| 01 | 3,000 | 3,000 | PASS |
| 02 | 2,000 | 2,000 | PASS |
| 03 | 33,000 | 33,000 | PASS |
| 04 | 12,700 | 12,700 | PASS |
| 05 | 425 | 425 | PASS |
| 06 | 2,880 | 2,880 | PASS |
| 07 | 16,000 | 16,000 | PASS |
| 08 | 17,600 | 17,600 | PASS |
| 09 | 5,700 | 5,700 | PASS |
| 10 | 54,000 | 54,000 | PASS |
| 11 | 279,150 | 279,150 | PASS |
| 12 | 154,400 | 154,400 | PASS |
| 13 | 2,410 | 2,410 | PASS |
| 14 | 1,840 | 1,840 | PASS |
| 15 | 760 | 760 | PASS |
| 16 | 6,800 | 6,800 | PASS |
| 17 | 2,400 | 2,400 | PASS |
| 18 | 3,920 | 3,920 | PASS |
| 19 | 9,999 | 9,999 | PASS |
| 20 | 15,100 | 15,100 | PASS |
| 21 | 1,800 | 1,800 | PASS |
| 22 | 26,020 | 26,020 | PASS |
| 23 | 9,900 | 9,900 | PASS |
| 24 | 17,460 | 17,460 | PASS |

Both initialization strategies reached the same optimal
objective value for every tested problem.

Different transportation plans may nevertheless achieve
the same optimal cost.

### Example: Problem 01

For the first transportation problem, the Northwest Corner
method generates an initial solution with a cost of 8,000.

The optimization algorithm reduces this cost to 3,000.

| Indicator | Value |
|-----------|------:|
| Initial transportation cost | 8,000 |
| Optimal transportation cost | 3,000 |
| Cost savings | 5,000 |
| Cost reduction | 62.5% |

---

## 📝 Execution Traces

The project includes a script that automatically records
the complete console output of each transportation resolution.

Each trace contains:

- The transportation cost matrix.
- Initialization steps.
- Balas-Hammer penalties.
- Selected transportation edges.
- Initial transportation quantities.
- Cycle detection and reconstruction.
- Connected component analysis.
- Graph completion.
- Vertex potentials.
- Potential and reduced cost matrices.
- Transportation adjustments along cycles.
- Degenerate pivot management.
- Optimal transportation solution.
- Final transportation cost.

### Generate All 48 Execution Traces

```bash
python generer_traces.py 3 2
```

Replace `3` and `2` with the actual group and team numbers.

The generated files follow the naming convention
specified in the project guidelines:

```text
traces/
├── 3-2-trace1-no.txt
├── 3-2-trace1-bh.txt
├── 3-2-trace2-no.txt
├── 3-2-trace2-bh.txt
├── ...
├── 3-2-trace24-no.txt
└── 3-2-trace24-bh.txt
```

The traces are generated directly from program execution,
rather than manually produced screenshots.

---

## 📊 Computational Complexity

The experimental framework compares the computational
performance of both initialization methods and their
impact on the optimization process.

### Random Problem Generation

For each matrix size n, a square cost matrix is generated
using random integers between 1 and 100.

A second random matrix is used to calculate supply and
demand values through row and column summation.

This guarantees that every generated transportation
problem is balanced.

A fixed random seed ensures reproducibility.

### Experimental Protocol

| Parameter | Value |
|-----------|-------|
| Matrix dimensions | n × n |
| Matrix sizes | 10, 40, 100, 400, 1000, 4000, 10000 |
| Target trials per size | 100 |
| Target random problems | 700 |
| Target optimization runs | 1400 |
| Timing function | `process_time_ns()` |
| Timing unit | Seconds |
| Execution mode | Sequential |
| Console output during measurements | Disabled |
| Data storage | CSV |

Both methods are evaluated on identical randomly
generated instances to ensure a fair comparison.

The initialization order alternates between trials
to reduce systematic execution-order bias.

### Performance Metrics

| Metric | Description |
|--------|-------------|
| θNO | Northwest Corner initialization time |
| θBH | Balas-Hammer initialization time |
| tNO | Optimization time after Northwest Corner |
| tBH | Optimization time after Balas-Hammer |
| θNO + tNO | Total Northwest Corner resolution time |
| θBH + tBH | Total Balas-Hammer resolution time |

### Performance Ratio

The relative performance of both methods is evaluated using:

$$
R(n) =
\frac{\theta_{NO}(n)+t_{NO}(n)}
{\theta_{BH}(n)+t_{BH}(n)}
$$

Interpretation:

- R > 1: Balas-Hammer is faster overall.
- R < 1: Northwest Corner is faster overall.
- R = 1: Both strategies require the same execution time.

### Theoretical Complexity

For square transportation problems of size n,
the current implementation has the following bounds
when console output is disabled:

| Operation | Time Complexity |
|-----------|-----------------|
| Random problem generation | O(n²) |
| Transportation matrix initialization | O(n²) |
| Northwest Corner allocations | O(n) |
| Complete Northwest Corner implementation | O(n²) |
| Balas-Hammer penalty calculation | O(n²) |
| Complete Balas-Hammer implementation | O(n³) |
| BFS on a transportation tree | O(n) |
| Graph construction with sorted basic edges | O(n log n) |
| Graph completion with sorted candidates | O(n² log n) |
| Reduced cost calculation | O(n²) |
| Improving edge selection | O(n²) |
| Ordinary stepping-stone iteration | O(n²) |

The total optimization complexity also depends on the
number of iterations required to reach an optimal solution.

These bounds describe the current implementation rather
than every possible implementation of the algorithms.

### Empirical Complexity Estimation

The experimental analysis uses the maximum execution
time observed for each tested matrix size.

A logarithmic regression estimates the exponent k
of a polynomial performance model:

$$
T(n) \approx an^k
$$

Therefore:

$$
\log T(n) \approx \log a + k\log n
$$

The estimated exponent describes the observed growth
of execution times.

Experimental maximums are not a formal mathematical
proof of worst-case complexity.

### Run a Preliminary Benchmark

```bash
python complexite.py --tailles 10 40 --essais 3 --sortie resultats/essai.csv
```

### Run the Main Benchmark

```bash
python complexite.py --tailles 10 40 100 --essais 100
```

Continue with larger instances:

```bash
python complexite.py --tailles 400 1000 --essais 100
```

Run the largest sizes if sufficient computational
resources are available:

```bash
python complexite.py --tailles 4000 10000 --essais 100
```

Alternatively, run the complete experimental protocol:

```bash
python complexite.py
```

Each completed trial is automatically saved in:

```text
resultats/mesures.csv
```

Interrupted experiments can be resumed without repeating
previously recorded trials.

Measurements from different hardware configurations or
different algorithm versions should not be combined
into the same experimental dataset.

### Generate Performance Charts

```bash
python graphiques.py
```

The visualization module generates:

| File | Description |
|------|-------------|
| `nuages_points.png` | Six execution time scatter plots |
| `enveloppes_superieures.png` | Six empirical upper envelopes and estimated exponents |
| `comparaison.png` | Performance ratios and maximum observed ratios |

### Experimental Limitations

A 10,000 × 10,000 transportation matrix contains
100 million cells.

The largest experiments may therefore require substantial
memory and CPU resources, particularly with the current
dense matrix implementation.

Incomplete experiments must be identified explicitly.
Missing measurements must not be replaced with
artificial performance data.

---

## 🛠️ Technologies and Tools

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C?style=flat-square)
![PyCharm](https://img.shields.io/badge/PyCharm-000000?style=flat-square&logo=pycharm&logoColor=white)
![Git](https://img.shields.io/badge/Git-F05032?style=flat-square&logo=git&logoColor=white)
![GitHub](https://img.shields.io/badge/GitHub-181717?style=flat-square&logo=github&logoColor=white)
![Markdown](https://img.shields.io/badge/Markdown-000000?style=flat-square&logo=markdown&logoColor=white)
![LaTeX](https://img.shields.io/badge/LaTeX-008080?style=flat-square&logo=latex&logoColor=white)

### Python Libraries

| Library | Usage |
|---------|-------|
| `collections` | FIFO queues and BFS |
| `pathlib` | File and directory management |
| `contextlib` | Console output redirection |
| `random` | Random transportation problems |
| `time` | CPU performance measurements |
| `csv` | Experimental data storage |
| `math` | Logarithmic complexity estimation |
| `argparse` | Command-line arguments |
| `platform` | Experimental environment information |
| `matplotlib` | Performance visualization |

---

## 👥 Team Organization

The project is organized into six complementary
development modules.

### Member 01 — Data Management and Utilities

- Transportation problem files.
- Data parsing and validation.
- Supply and demand balance verification.
- Aligned matrix formatting.
- Transportation cost calculation.

**Files:** `utilitaires.py`, `problemes/`

### Member 02 — Initialization Algorithms

- Northwest Corner method.
- Balas-Hammer method.
- Penalty calculation.
- Edge selection.
- Initial transportation solutions.

**File:** `initialisation.py`

### Member 03 — Graph Theory and BFS

- Bipartite graph construction.
- Breadth-First Search.
- Parent tracking.
- Cycle detection and reconstruction.
- Connected component identification.
- Connectivity verification.
- Graph completion.
- Zero-quantity basic edge management.

**File:** `graphe.py`

### Member 04 — Transportation Optimization

- Transportation adjustment along cycles.
- Vertex potential calculation.
- Potential and reduced costs.
- Improving edge selection.
- Degenerate pivot management.
- Stepping-stone optimization.

**File:** `marche_pied.py`

### Member 05 — Integration and Testing

- Interactive command-line interface.
- Module integration.
- Automated integration tests.
- Optimality validation.
- Execution trace generation.

**Files:** `main.py`, `tests.py`, `generer_traces.py`, `traces/`

### Member 06 — Computational Complexity

- Random balanced problem generation.
- CPU performance measurements.
- Experimental data storage.
- Empirical complexity estimation.
- Performance comparison.
- Chart generation.
- Complexity analysis report.

**Files:** `complexite.py`, `graphiques.py`,
`resultats/`, `graphiques/`, `rapport.pdf`

---

## ✅ Project Status

### Implemented and Validated

- [x] 24 transportation problem files.
- [x] Data loading and validation.
- [x] Transportation cost calculation.
- [x] Aligned matrix display.
- [x] Northwest Corner initialization.
- [x] Balas-Hammer initialization.
- [x] Graph construction and BFS.
- [x] Cycle detection and reconstruction.
- [x] Connectivity verification.
- [x] Graph completion.
- [x] Potential and reduced cost calculation.
- [x] Stepping-stone optimization.
- [x] Degenerate pivot management.
- [x] Interactive command-line interface.
- [x] Automated integration tests.
- [x] Successful validation of all 24 problem instances.
- [x] Successful validation of 48 optimization runs.

### Implemented — Execution and Validation Pending

- [x] Execution trace generation script.
- [x] Random problem generation.
- [x] CPU benchmarking framework.
- [x] Resumable experimental data storage.
- [x] Complexity estimation module.
- [x] Performance visualization module.

### Remaining Deliverables

- [ ] Generate and verify all 48 execution traces.
- [ ] Complete computational performance experiments.
- [ ] Generate experimental performance charts.
- [ ] Finalize the four-page complexity report.
- [ ] Finalize the oral presentation slides.

---

## 🎓 Academic Information

| Information | Details |
|-------------|---------|
| Institution | EFREI Paris |
| Department | Mathematics |
| Course | Operations Research |
| Semester | S5 |
| Academic year | 2026–2027 |
| Team size | 6 students |
| Programming language | Python |
| Submission deadline | December 12, 2026 |
| Complexity report | Maximum 4 pages |
| Oral presentation | 10 minutes |
| Individual questions | 20 minutes |

---

## 🤝 Contributors

Developed collaboratively by six engineering students
at EFREI Paris.

The project combines mathematical modeling, software
engineering, graph algorithms and experimental
performance analysis.

Each team member contributes to a dedicated module
while participating in integration, validation
and academic documentation.

---

## 📚 References

- EFREI Paris — Operations Research Project Guidelines, 2026–2027.
- Operations Research course materials.
- Transportation problem and transportation simplex methods.
- Graph theory and Breadth-First Search.
- [Python Documentation](https://docs.python.org/3/)
- [Matplotlib Documentation](https://matplotlib.org/stable/)
- [Mermaid Documentation](https://mermaid.js.org/)

---

<div align="center">

**Transportation Optimization Solver**

EFREI Paris · Operations Research · 2026–2027

Mathematics • Algorithms • Graph Theory • Optimization

![Tests](https://img.shields.io/badge/Tests-24%2F24-brightgreen?style=flat-square)
![Optimization](https://img.shields.io/badge/Validated_Resolutions-48%2F48-brightgreen?style=flat-square)
![Made with Python](https://img.shields.io/badge/Made_with-Python-3776AB?style=flat-square&logo=python&logoColor=white)

</div>
