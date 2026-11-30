# Project Documentation
## Computer Network Failure and Resilience Analyzer

### 1. Introduction
Computer networks connect devices through communication links. Router or link failures can affect network connectivity.

This project uses graph algorithms to analyze network structure and simulate failures.

### 2. Problem Statement
Network administrators need to identify disconnected devices and understand which routers or communication links have the greatest impact when failures occur.

### 3. System Objectives
- Analyze network topology.
- Identify connected components.
- Find shortest paths.
- Simulate router failures.
- Simulate communication link failures.
- Identify articulation points and bridges.
- Evaluate network resilience.

### 4. Dataset Description
Dataset: AS-20000102

Source: Stanford Network Analysis Project (SNAP)

Network type: Undirected graph

Nodes: 6,474

Edges: 13,895

### 5. Algorithms Used

**Breadth First Search (BFS):**
Traverses the graph level by level.

**Depth First Search (DFS):**
Explores graph branches before backtracking.

**Shortest Path:**
Finds a route between selected network devices.

**Connected Components:**
Identifies separate connected groups in a network.

**Tarjan's Algorithm:**
Identifies articulation points and bridges efficiently.

### 6. Failure Simulation

**Node Failure:**
Removes a selected router and analyzes the resulting network connectivity.

**Edge Failure:**
Removes a communication link and checks whether alternate paths maintain connectivity.

### 7. Performance Comparison
Tarjan's algorithm is compared with repeated graph traversal using a smaller test graph.

Both algorithms produced matching articulation point and bridge results in the recorded experiment.

### 8. Dashboard
The Streamlit dashboard provides network overview, visualization, shortest path analysis, failure simulation, critical point analysis, and performance comparison.

### 9. Conclusion
The project demonstrates how graph algorithms can help analyze computer network connectivity and resilience.
