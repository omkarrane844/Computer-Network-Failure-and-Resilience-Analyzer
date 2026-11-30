
import networkx as nx
from pathlib import Path


class NetworkDatasetLoader:

    def __init__(self, file_path):
        self.file_path = Path(file_path)
        self.graph = nx.Graph()

    def load_dataset(self):

        if not self.file_path.exists():
            raise FileNotFoundError(
                f"Dataset not found: {self.file_path}"
            )

        print("Loading network dataset...")

        self.graph = nx.read_edgelist(
            self.file_path,
            comments="#",
            nodetype=int,
            create_using=nx.Graph()
        )

        print("Dataset loaded successfully!")

        return self.graph

    def get_network_info(self):

        if self.graph.number_of_nodes() == 0:
            raise ValueError("Load the dataset first.")

        print("\n===== NETWORK INFORMATION =====")

        print("Number of Nodes:",
              self.graph.number_of_nodes())

        print("Number of Edges:",
              self.graph.number_of_edges())

        print("Is Directed:",
              nx.is_directed(self.graph))

        print("Is Connected:",
              nx.is_connected(self.graph))

        print("Connected Components:",
              nx.number_connected_components(self.graph))

        print("================================")

        return {
            "nodes": self.graph.number_of_nodes(),
            "edges": self.graph.number_of_edges(),
            "connected": nx.is_connected(self.graph),
            "components": nx.number_connected_components(
                self.graph
            )
        }
