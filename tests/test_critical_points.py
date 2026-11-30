from src.connectivity.critical_points import CriticalPointAnalyzer
import networkx as nx


def test_articulation_point_and_bridges():
    graph = nx.Graph()
    graph.add_edges_from([
        (1, 2),
        (2, 3)
    ])

    analyzer = CriticalPointAnalyzer(graph)
    result = analyzer.find_critical_points()

    assert result["articulation_points"] == [2]
    assert result["bridges"] == [(1, 2), (2, 3)]


def test_triangle_has_no_critical_points():
    graph = nx.Graph()
    graph.add_edges_from([
        (1, 2),
        (2, 3),
        (3, 1)
    ])

    analyzer = CriticalPointAnalyzer(graph)
    result = analyzer.find_critical_points()

    assert result["articulation_points"] == []
    assert result["bridges"] == []


def test_disconnected_graph():
    graph = nx.Graph()
    graph.add_edges_from([
        (1, 2),
        (2, 3),
        (4, 5),
        (5, 6)
    ])

    analyzer = CriticalPointAnalyzer(graph)
    result = analyzer.find_critical_points()

    assert result["articulation_points"] == [2, 5]
    assert result["total_bridges"] == 4
