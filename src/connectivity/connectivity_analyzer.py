
class ConnectivityAnalyzer:

    def __init__(self, graph):
        self.graph = graph

    # Find all connected components using DFS
    def find_connected_components(self):

        visited = set()
        components = []

        for node in self.graph.nodes():

            if node not in visited:

                component = []
                stack = [node]
                visited.add(node)

                while stack:

                    current = stack.pop()
                    component.append(current)

                    for neighbor in self.graph.neighbors(current):

                        if neighbor not in visited:
                            visited.add(neighbor)
                            stack.append(neighbor)

                components.append(component)

        return components

    # Find isolated devices
    def find_isolated_nodes(self):

        isolated_nodes = []

        for node in self.graph.nodes():

            if self.graph.degree(node) == 0:
                isolated_nodes.append(node)

        return isolated_nodes

    # Generate connectivity report
    def get_connectivity_report(self):

        components = self.find_connected_components()
        isolated_nodes = self.find_isolated_nodes()

        print("\n===== CONNECTIVITY ANALYSIS =====")

        print("Total Connected Components:",
              len(components))

        print("Total Isolated Devices:",
              len(isolated_nodes))

        print("Network Is Connected:",
              len(components) == 1)

        print("\nComponent Details:")

        for index, component in enumerate(components, start=1):

            print(
                f"Component {index}: "
                f"{len(component)} nodes"
            )

        print("\nIsolated Devices:", isolated_nodes[:20])

        print("=================================")

        return {
            "total_components": len(components),
            "isolated_devices": len(isolated_nodes),
            "is_connected": len(components) == 1,
            "component_sizes": [
                len(component) for component in components
            ]
        }
