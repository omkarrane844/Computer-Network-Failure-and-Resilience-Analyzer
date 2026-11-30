
import sys


class CriticalPointAnalyzer:

    def __init__(self, graph):
        self.graph = graph

    def find_critical_points(self):

        sys.setrecursionlimit(
            max(10000, self.graph.number_of_nodes() + 100)
        )

        discovery = {}
        low = {}
        parent = {}

        articulation_points = set()
        bridges = []

        timer = [0]

        def dfs(node):

            discovery[node] = timer[0]
            low[node] = timer[0]

            timer[0] += 1

            children = 0

            for neighbor in self.graph.neighbors(node):

                if neighbor not in discovery:

                    parent[neighbor] = node
                    children += 1

                    dfs(neighbor)

                    low[node] = min(
                        low[node],
                        low[neighbor]
                    )

                    # Articulation point condition
                    if node not in parent and children > 1:
                        articulation_points.add(node)

                    if (
                        node in parent
                        and low[neighbor] >= discovery[node]
                    ):
                        articulation_points.add(node)

                    # Bridge condition
                    if low[neighbor] > discovery[node]:

                        bridges.append(
                            tuple(sorted((node, neighbor)))
                        )

                elif parent.get(node) != neighbor:

                    low[node] = min(
                        low[node],
                        discovery[neighbor]
                    )

        # Handle disconnected graphs too
        for node in self.graph.nodes():

            if node not in discovery:
                dfs(node)

        return {
            "articulation_points": sorted(articulation_points),
            "bridges": sorted(bridges),
            "total_articulation_points": len(articulation_points),
            "total_bridges": len(bridges)
        }

    def display_report(self):

        result = self.find_critical_points()

        print("\n===== NETWORK CRITICAL POINTS =====")

        print(
            "Total Articulation Points:",
            result["total_articulation_points"]
        )

        print(
            "Total Bridges:",
            result["total_bridges"]
        )

        print(
            "\nFirst 20 Articulation Points:",
            result["articulation_points"][:20]
        )

        print(
            "\nFirst 20 Bridges:",
            result["bridges"][:20]
        )

        print("===================================")

        return result
