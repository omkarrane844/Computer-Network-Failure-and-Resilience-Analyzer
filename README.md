# Project Documentation
## Computer Network Failure and Resilience Analyzer

### 1. Introduction

Computer networks connect devices through communication links. Router or link failures can affect network connectivity.

This project uses graph algorithms to analyze network structure, simulate failures, and evaluate network resilience.

The application provides an interactive Streamlit dashboard to explore network topology, analyze connectivity, and compare failure scenarios.

### 2. Problem Statement

Network administrators need to identify disconnected devices and understand which routers or communication links have the greatest impact when failures occur.

The project analyzes network connectivity and evaluates how different router and communication link failures affect the network.

### 3. System Objectives

- Analyze network topology.
- Identify connected components.
- Find shortest paths.
- Implement BFS and DFS traversal.
- Simulate router failures.
- Simulate communication link failures.
- Identify articulation points and bridges.
- Compare different network failure scenarios.
- Evaluate network resilience.
- Compare Tarjan's algorithm with repeated graph traversal.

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

**Resilience Scenario Comparison:**

Allows users to select multiple routers and communication links for failure analysis.

Each selected failure scenario is evaluated independently against the original network.

The comparison displays:

- Network components before and after failure.
- Change in the number of connected components.
- Largest connected component before and after failure.
- Change in largest component size.
- Network connectivity status after failure.

### 7. Performance Comparison

Tarjan's algorithm is compared with repeated graph traversal using a smaller test graph.

Both algorithms produced matching articulation point and bridge results in the recorded experiment.

The performance comparison measures the execution time of both approaches.

### 8. Dashboard

The Streamlit dashboard provides the following features:

1. Network Overview
2. Network Topology Visualization
3. BFS and DFS Traversal
4. Shortest Path Analysis
5. Failure Simulation
6. Resilience Scenario Comparison
7. Critical Point Analysis
8. Performance Comparison

The dashboard allows users to interact with the network and explore the impact of different failure scenarios.

### 9. Testing

The project includes automated unit tests using Pytest.

The tests cover:

- Dataset loading.
- BFS and DFS traversal.
- Network connectivity.
- Shortest path.
- Node and edge failure simulation.
- Resilience scenario comparison.
- Critical point detection.
- Performance comparison.

The recorded final test run completed with 29 passed tests.

The network visualization test also completed successfully and generated the network topology image.

### 10. Conclusion

The project demonstrates how graph algorithms can help analyze computer network connectivity and resilience.

It identifies critical routers and communication links, simulates network failures, and evaluates their impact on connectivity.

The application provides an interactive dashboard for exploring network topology, comparing failure scenarios, and analyzing algorithm performance.
