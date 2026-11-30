
import networkx as nx

from src.connectivity.performance_comparator import PerformanceComparator


def test_performance_comparison():
    graph = nx.Graph()

    graph.add_edges_from([
        (1, 2),
        (2, 3),
        (3, 1),
        (3, 4),
        (4, 5)
    ])

    comparator = PerformanceComparator(graph)

    result = comparator.compare_performance(max_nodes=5)

    assert result is not None
    assert result["test_nodes"] == 5
    assert result["test_edges"] == 5
    assert result["tarjan_time"] >= 0
    assert result["repeated_time"] >= 0
    assert result["articulation_match"] is True
    assert result["bridge_match"] is True
