
from collections import deque
from time import perf_counter

from src.connectivity.critical_points import CriticalPointAnalyzer


class PerformanceComparator:

    def __init__(self, graph):
        self.graph = graph

    # Select a connected subgraph of maximum 300 nodes
    def create_test_subgraph(self, max_nodes=300):

        if self.graph.number_of_nodes() == 0:
            raise ValueError("Graph is empty.")

        start = next(iter(self.graph.nodes()))

        visited = {start}
        queue = deque([start])

        while queue and len(visited) < max_nodes:

            current = queue.popleft()

            for neighbor in self.graph.neighbors(current):

                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)

                    if len(visited) == max_nodes:
                        break

        return self.graph.subgraph(visited).copy()

    # Count components using BFS
    def count_components(self, graph):

        visited = set()
        components = 0

        for node in graph.nodes():

            if node not in visited:

                components += 1
                queue = deque([node])
                visited.add(node)

                while queue:

                    current = queue.popleft()

                    for neighbor in graph.neighbors(current):

                        if neighbor not in visited:
                            visited.add(neighbor)
                            queue.append(neighbor)

        return components

    # Repeated node and edge failure traversal
    def repeated_traversal(self, graph):

        baseline = self.count_components(graph)

        articulation_points = set()
        bridges = []

        start_time = perf_counter()

        # Test every node failure
        for node in list(graph.nodes()):

            test_graph = graph.copy()
            test_graph.remove_node(node)

            if self.count_components(test_graph) > baseline:
                articulation_points.add(node)

        # Test every edge failure
        for source, destination in list(graph.edges()):

            test_graph = graph.copy()
            test_graph.remove_edge(source, destination)

            if self.count_components(test_graph) > baseline:
                bridges.append(
                    tuple(sorted((source, destination)))
                )

        elapsed = perf_counter() - start_time

        return {
            "articulation_points": sorted(articulation_points),
            "bridges": sorted(bridges),
            "time": elapsed
        }

    # Compare Tarjan and repeated traversal
    def compare_performance(self, max_nodes=300):

        test_graph = self.create_test_subgraph(max_nodes)

        print("\n===== PERFORMANCE COMPARISON =====")

        print("Test Graph Nodes:", test_graph.number_of_nodes())
        print("Test Graph Edges:", test_graph.number_of_edges())

        # Tarjan algorithm
        start_time = perf_counter()

        tarjan_result = CriticalPointAnalyzer(
            test_graph
        ).find_critical_points()

        tarjan_time = perf_counter() - start_time

        # Repeated traversal
        repeated_result = self.repeated_traversal(test_graph)

        print("\n--- Tarjan Algorithm ---")
        print("Articulation Points:",
              tarjan_result["total_articulation_points"])
        print("Bridges:",
              tarjan_result["total_bridges"])
        print("Execution Time:",
              round(tarjan_time, 6), "seconds")

        print("\n--- Repeated Graph Traversal ---")
        print("Articulation Points:",
              len(repeated_result["articulation_points"]))
        print("Bridges:",
              len(repeated_result["bridges"]))
        print("Execution Time:",
              round(repeated_result["time"], 6), "seconds")

        # Verify both methods produce the same results
        same_articulation_points = (
            tarjan_result["articulation_points"]
            == repeated_result["articulation_points"]
        )

        same_bridges = (
            tarjan_result["bridges"]
            == repeated_result["bridges"]
        )

        print("\n--- Correctness Check ---")
        print("Articulation Results Match:",
              same_articulation_points)
        print("Bridge Results Match:",
              same_bridges)

        if tarjan_time > 0:
            speed_ratio = repeated_result["time"] / tarjan_time

            print("\nRepeated Traversal / Tarjan Time Ratio:",
                  round(speed_ratio, 2))

        return {
            "tarjan_time": tarjan_time,
            "repeated_time": repeated_result["time"],
            "articulation_match": same_articulation_points,
            "bridge_match": same_bridges,
            "test_nodes": test_graph.number_of_nodes(),
            "test_edges": test_graph.number_of_edges()
        }
