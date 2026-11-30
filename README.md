# 🌐 Computer Network Failure and Resilience Analyzer

A Python-based application that analyzes computer network connectivity, simulates network failures, and evaluates network resilience using graph algorithms.

The project provides an interactive **Streamlit dashboard** to explore network topology, identify critical routers and links, and compare the impact of different failure scenarios.

## 📌 Project Overview

Computer networks consist of interconnected devices and communication links. When a router or communication link fails, network connectivity may be affected.

This project uses graph theory and algorithms to understand network structure and evaluate how failures affect connectivity.

## 🎯 Objectives

- Model computer networks using graphs.
- Analyze network connectivity and connected components.
- Implement Breadth First Search (BFS) and Depth First Search (DFS).
- Find shortest paths between network devices.
- Simulate router and communication link failures.
- Identify articulation points and bridges.
- Compare network resilience under different failure scenarios.
- Compare Tarjan's algorithm with repeated graph traversal.

## ✨ Features

1. **Network Overview** – View nodes, edges, connected components, and isolated devices.
2. **Network Visualization** – Visualize network topology.
3. **BFS and DFS Traversal** – Explore network nodes using graph traversal algorithms.
4. **Shortest Path Analysis** – Find the shortest path between two nodes.
5. **Node Failure Simulation** – Analyze the impact of router failures.
6. **Edge Failure Simulation** – Analyze the impact of communication link failures.
7. **Resilience Scenario Comparison** – Compare multiple router and link failure scenarios.
8. **Critical Point Analysis** – Identify articulation points and bridges using Tarjan's algorithm.
9. **Performance Analysis** – Compare Tarjan's algorithm with repeated graph traversal.

## 🛠️ Technologies Used

- Python
- NetworkX
- Streamlit
- Matplotlib
- Pandas
- Pytest

## 📊 Dataset

**Source:** Stanford Network Analysis Project (SNAP)

**Dataset:** AS-20000102 Autonomous Systems Graph

| Property | Value |
|---|---:|
| Network Type | Undirected Graph |
| Total Nodes | 6,474 |
| Total Edges | 13,895 |

## 🧠 DSA Concepts

- Graphs
- Breadth First Search (BFS)
- Depth First Search (DFS)
- Connected Components
- Shortest Path
- Graph Connectivity
- Articulation Points
- Bridges
- Tarjan's Algorithm
- Failure Simulation

## 📁 Project Structure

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

## ⚙️ Installation and Setup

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

## 🧪 Testing

Run all automated unit tests:

```bash
python -m pytest tests/ -v
```

Run the network visualization test separately:

```bash
python -m tests.test_visualization
```

**Recorded Test Result:** 29 automated tests passed.

## ⚡ Performance Analysis

The project compares Tarjan's algorithm with repeated graph traversal for identifying articulation points and bridges.

The performance comparison checks whether both approaches produce matching results on the selected test graph.

## 🖥️ Dashboard Modules

The Streamlit dashboard includes:

- Network Overview
- Network Visualization
- BFS and DFS Traversal
- Shortest Path
- Failure Simulation
- Resilience Scenario Comparison
- Critical Points
- Performance Analysis

## 🏁 Conclusion

The Computer Network Failure and Resilience Analyzer demonstrates how graph algorithms can be applied to computer network analysis.

It helps identify critical routers and communication links, simulate network failures, analyze connectivity changes, and evaluate network resilience through an interactive dashboard.

---

**Developed using Python, NetworkX, and Streamlit.**
