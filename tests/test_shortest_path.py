from src.connectivity.shortest_path import ShortestPathFinder
import networkx as nx
import pytest


def test_shortest_path_is_correct():
    graph = nx.Graph()
    graph.add_edges_from([
        (1, 2),
        (2, 3),
        (1, 3),
        (3, 4)
    ])

    finder = ShortestPathFinder(graph)
    path = finder.find_shortest_path(1, 4)

    assert path == [1, 3, 4]
    assert len(path) - 1 == 2


def test_no_path_exists():
    graph = nx.Graph()
    graph.add_edge(1, 2)
    graph.add_edge(3, 4)

    finder = ShortestPathFinder(graph)

    assert finder.find_shortest_path(1, 4) is None


def test_invalid_source_node():
    graph = nx.Graph()
    graph.add_edge(1, 2)

    finder = ShortestPathFinder(graph)

    with pytest.raises(ValueError):
        finder.find_shortest_path(99, 2)


def test_invalid_destination_node():
    graph = nx.Graph()
    graph.add_edge(1, 2)

    finder = ShortestPathFinder(graph)

    with pytest.raises(ValueError):
        finder.find_shortest_path(1, 99)
