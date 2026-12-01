# 🌐 Computer Network Failure and Resilience Analyzer

A Python-based application that analyzes computer network connectivity, simulates network failures, and evaluates network resilience using graph algorithms.

The project provides an interactive **Streamlit dashboard** to explore network topology, identify critical routers and links, and compare the impact of different failure scenarios.

## 📌 1. Project Overview

Computer networks consist of interconnected devices and communication links. When a router or communication link fails, network connectivity may be affected.

This project uses graph theory and algorithms to understand network structure and evaluate how failures affect connectivity.

## 🎯 2. Objectives

- Model computer networks using graphs.
- Analyze network connectivity and connected components.
- Implement Breadth First Search (BFS) and Depth First Search (DFS).
- Find shortest paths between network devices.
- Simulate node and edge failures.
- Identify articulation points and bridges.
- Compare network resilience under different failure scenarios.
- Compare Tarjan's algorithm with repeated graph traversal.

## ✨ 3. Features

1. **Network Overview** – View nodes, edges, connected components, and isolated devices.
2. **Network Visualization** – Visualize network topology.
3. **BFS and DFS Traversal** – Explore network nodes using graph traversal algorithms.
4. **Shortest Path Analysis** – Find the shortest path between two nodes.
5. **Node Failure Simulation** – Analyze the impact of router failures.
6. **Edge Failure Simulation** – Analyze the impact of communication link failures.
7. **Resilience Scenario Comparison** – Compare multiple router and link failure scenarios.
8. **Critical Point Analysis** – Identify articulation points and bridges using Tarjan's algorithm.
9. **Performance Analysis** – Compare Tarjan's algorithm with repeated graph traversal.

### Resilience Scenario Comparison

- Select multiple routers and communication links.
- Evaluate each selected failure scenario independently against the original network.
- Compare connected components before and after each failure.
- Examine changes in the largest connected component.
- View network connectivity status and results in a comparison table.

**Note:** Multiple selected failures are evaluated as separate scenarios, not as one combined simultaneous failure.

## 🛠️ 4. Technologies Used

- Python
- NetworkX
- Streamlit
- Matplotlib
- Pandas
- Pytest

## 📊 5. Dataset

**Source:** Stanford Network Analysis Project (SNAP)

**Dataset:** AS-20000102 Autonomous Systems Graph

| Property | Value |
|---|---:|
| Network Type | Undirected Graph |
| Total Nodes | 6,474 |
| Total Edges | 13,895 |

## 🧠 6. DSA Concepts

- Graphs
- Breadth First Search (BFS)
- Depth First Search (DFS)
- Connected Components
- Shortest Path
- Graph Connectivity
- Articulation Points
- Bridges
- Tarjan's Algorithm
- Network Resilience Analysis
- Failure Simulation

## 📁 7. Project Structure

```text
Computer Network Failure and Resilience Analyzer/
├── data/
│   ├── raw/
│   └── processed/
├── docs/
├── results/
├── src/
│   ├── topology/
│   ├── traversal/
│   ├── connectivity/
│   ├── failure_simulation/
│   └── interface/
├── tests/
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

## ⚙️ 8. Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/omkarrane844/Computer-Network-Failure-and-Resilience-Analyzer.git
```

### 2. Navigate to the Project Folder

```bash
cd Computer-Network-Failure-and-Resilience-Analyzer
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 6. Run the Streamlit Application

```bash
streamlit run app.py
```

The application will open in your browser, usually at:

```text
http://localhost:8501
```

## 🧪 9. Testing

Run all automated unit tests:

```bash
python -m pytest tests/ -v
```

Run the network visualization test separately:

```bash
python -m tests.test_visualization
```

The automated tests cover dataset loading, traversal, connectivity, shortest paths, failure simulation, resilience scenario comparison, critical point detection, and performance comparison.

The recorded final automated test run completed with **29 passed tests**. The visualization script also completed successfully and generated `results/network_topology.png`.

## ⚡ 10. Performance Analysis

The project compares Tarjan's algorithm with repeated graph traversal for identifying articulation points and bridges on a selected smaller test graph.

Both approaches produced matching results in the recorded experiment. Execution times depend on the selected test graph and runtime environment.

## 🖥️ 11. Dashboard Modules

The Streamlit dashboard includes:

- Network Overview
- Network Visualization
- BFS and DFS Traversal
- Shortest Path
- Failure Simulation
- Resilience Scenario Comparison
- Critical Points
- Performance Analysis

## 🏁 12. Conclusion

The Computer Network Failure and Resilience Analyzer demonstrates how graph algorithms can be applied to computer network analysis.

It helps identify critical routers and communication links, simulate network failures, analyze connectivity changes, and evaluate network resilience through an interactive dashboard.

---

**Developed using Python, NetworkX, and Streamlit.**