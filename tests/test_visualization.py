
from src.topology.dataset_loader import NetworkDatasetLoader

from src.connectivity.critical_points import CriticalPointAnalyzer

from src.interface.network_visualizer import NetworkVisualizer


# Load dataset
dataset_path = "data/processed/as20000102.txt"

loader = NetworkDatasetLoader(dataset_path)
graph = loader.load_dataset()

# Find critical points
analyzer = CriticalPointAnalyzer(graph)

critical_result = analyzer.find_critical_points()

# Initialize visualizer
visualizer = NetworkVisualizer(graph)

# Generate network visualization
visualizer.visualize_network(
    max_nodes=100,
    critical_nodes=critical_result["articulation_points"]
)

print("\nVisualization completed successfully!")
