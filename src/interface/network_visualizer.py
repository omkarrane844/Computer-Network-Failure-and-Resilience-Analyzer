
import matplotlib.pyplot as plt
import networkx as nx


class NetworkVisualizer:

    def __init__(self, graph):
        self.graph = graph

    def visualize_network(
        self,
        max_nodes=100,
        critical_nodes=None,
        save_path="results/network_topology.png"
    ):

        if self.graph.number_of_nodes() == 0:
            raise ValueError("Network graph is empty.")

        # Select a connected sample for visualization
        start = next(iter(self.graph.nodes()))

        selected_nodes = {start}
        queue = [start]

        while queue and len(selected_nodes) < max_nodes:

            current = queue.pop(0)

            for neighbor in self.graph.neighbors(current):

                if neighbor not in selected_nodes:
                    selected_nodes.add(neighbor)
                    queue.append(neighbor)

                    if len(selected_nodes) >= max_nodes:
                        break

        subgraph = self.graph.subgraph(selected_nodes).copy()

        # Layout
        positions = nx.spring_layout(
            subgraph,
            seed=42,
            k=0.5
        )

        # Critical nodes within selected graph
        critical_nodes = set(critical_nodes or [])
        highlighted = critical_nodes.intersection(subgraph.nodes())

        normal_nodes = [
            node for node in subgraph.nodes()
            if node not in highlighted
        ]

        plt.figure(figsize=(14, 10))

        # Draw edges
        nx.draw_networkx_edges(
            subgraph,
            positions,
            alpha=0.4,
            width=0.7
        )

        # Draw normal nodes
        nx.draw_networkx_nodes(
            subgraph,
            positions,
            nodelist=normal_nodes,
            node_size=35,
            node_color="skyblue"
        )

        # Draw critical nodes
        if highlighted:

            nx.draw_networkx_nodes(
                subgraph,
                positions,
                nodelist=list(highlighted),
                node_size=100,
                node_color="red"
            )

        plt.title("Computer Network Topology")
        plt.axis("off")

        plt.tight_layout()
        plt.savefig(save_path, dpi=200)
        plt.show()

        print("\nNetwork visualization saved:", save_path)

        return subgraph
