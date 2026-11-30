
import networkx as nx


class NetworkFailureSimulator:

    def __init__(self, graph):
        self.original_graph = graph.copy()

    # Calculate network status
    def get_network_status(self, graph):

        components = list(nx.connected_components(graph))

        largest_component = (
            max(len(c) for c in components)
            if components else 0
        )

        return {
            "nodes": graph.number_of_nodes(),
            "edges": graph.number_of_edges(),
            "components": len(components),
            "is_connected": nx.is_connected(graph)
            if graph.number_of_nodes() > 0 else False,
            "largest_component": largest_component
        }

    # Simulate node failure
    def simulate_node_failure(self, node):

        if node not in self.original_graph:
            raise ValueError(f"Node {node} does not exist.")

        failed_graph = self.original_graph.copy()

        failed_graph.remove_node(node)

        print("\n===== NODE FAILURE SIMULATION =====")
        print("Failed Node:", node)

        return self.compare_networks(
            self.original_graph,
            failed_graph
        )

    # Simulate edge failure
    def simulate_edge_failure(self, source, destination):

        if not self.original_graph.has_edge(source, destination):
            raise ValueError(
                f"Edge ({source}, {destination}) does not exist."
            )

        failed_graph = self.original_graph.copy()

        failed_graph.remove_edge(source, destination)

        print("\n===== EDGE FAILURE SIMULATION =====")
        print("Failed Link:", source, "<->", destination)

        return self.compare_networks(
            self.original_graph,
            failed_graph
        )

    # Compare before and after failure
    def compare_networks(self, original, failed):

        before = self.get_network_status(original)
        after = self.get_network_status(failed)

        print("\nBefore Failure:")
        print(before)

        print("\nAfter Failure:")
        print(after)

        print("\nConnectivity Change:")
        print(
            "Components increased by:",
            after["components"] - before["components"]
        )

        print(
            "Largest component size change:",
            after["largest_component"] - before["largest_component"]
        )

        result = {
            "before": before,
            "after": after,
            "components_change": (
                after["components"] - before["components"]
            )
        }

        return result

    # Compare multiple failure scenarios
    def compare_failure_scenarios(self, scenarios):

        results = []

        for scenario in scenarios:

            failed_graph = self.original_graph.copy()

            scenario_type = scenario.get("type")
            scenario_name = scenario.get("name", "Unnamed Scenario")

            if scenario_type == "node":

                node = scenario.get("node")

                if node not in failed_graph:
                    raise ValueError(f"Node {node} does not exist.")

                failed_graph.remove_node(node)

                failure_details = f"Node Failure: {node}"

            elif scenario_type == "edge":

                source = scenario.get("source")
                destination = scenario.get("destination")

                if not failed_graph.has_edge(source, destination):
                    raise ValueError(
                        f"Edge ({source}, {destination}) does not exist."
                    )

                failed_graph.remove_edge(source, destination)

                failure_details = f"Edge Failure: {source} - {destination}"

            else:
                raise ValueError("Scenario type must be 'node' or 'edge'.")

            before = self.get_network_status(self.original_graph)
            after = self.get_network_status(failed_graph)

            results.append({
                "scenario": scenario_name,
                "failure": failure_details,
                "before": before,
                "after": after,
                "components_change": (
                    after["components"] - before["components"]
                ),
                "largest_component_change": (
                    after["largest_component"] -
                    before["largest_component"]
                )
            })

        return results
