
import networkx as nx

from src.connectivity.critical_points import CriticalPointAnalyzer


def test_articulation_point_detection():

    graph = nx.Graph()

    graph.add_edges_from([
        (0, 1),
        (1, 2)
    ])

    analyzer = CriticalPointAnalyzer(graph)
    result = analyzer.find_critical_points()

    assert result["articulation_points"] == [1]


def test_bridge_detection():

    graph = nx.Graph()

    graph.add_edges_from([
        (0, 1),
        (1, 2)
    ])

    analyzer = CriticalPointAnalyzer(graph)
    result = analyzer.find_critical_points()

    assert result["bridges"] == [(0, 1), (1, 2)]


def test_triangle_has_no_critical_points():

    graph = nx.Graph()

    graph.add_edges_from([
        (0, 1),
        (1, 2),
        (2, 0)
    ])

    analyzer = CriticalPointAnalyzer(graph)
    result = analyzer.find_critical_points()

    assert result["articulation_points"] == []
    assert result["bridges"] == []


def test_disconnected_graph():

    graph = nx.Graph()

    graph.add_edges_from([
        (0, 1),
        (2, 3),
        (3, 4)
    ])

    analyzer = CriticalPointAnalyzer(graph)
    result = analyzer.find_critical_points()

    assert result["articulation_points"] == [3]
