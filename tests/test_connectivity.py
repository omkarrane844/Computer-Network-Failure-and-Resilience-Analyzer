
import networkx as nx

from src.connectivity.connectivity_analyzer import ConnectivityAnalyzer


def test_multiple_connected_components():
    graph = nx.Graph()
    graph.add_edges_from([(1, 2), (2, 3), (4, 5)])
    graph.add_node(6)

    analyzer = ConnectivityAnalyzer(graph)
    report = analyzer.get_connectivity_report()

    assert report["total_components"] == 3
    assert report["is_connected"] is False


def test_isolated_nodes():
    graph = nx.Graph()
    graph.add_edges_from([(1, 2), (2, 3)])
    graph.add_node(4)

    analyzer = ConnectivityAnalyzer(graph)
    report = analyzer.get_connectivity_report()

    assert report["isolated_devices"] == 1
    assert report["total_components"] == 2
