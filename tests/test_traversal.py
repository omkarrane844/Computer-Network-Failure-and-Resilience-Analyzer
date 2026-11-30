
import networkx as nx

from src.traversal.graph_traversal import GraphTraversal


def create_test_graph():
    graph = nx.Graph()
    graph.add_edges_from([
        (0, 1),
        (0, 2),
        (1, 3),
        (2, 4)
    ])
    return graph


def test_bfs():
    graph = create_test_graph()
    traversal = GraphTraversal(graph)

    result = traversal.bfs(0)

    assert result == [0, 1, 2, 3, 4]


def test_dfs():
    graph = create_test_graph()
    traversal = GraphTraversal(graph)

    result = traversal.dfs(0)

    assert result == [0, 2, 4, 1, 3]


def test_bfs_invalid_node():
    graph = create_test_graph()
    traversal = GraphTraversal(graph)

    try:
        traversal.bfs(99)
        assert False, "Expected ValueError"
    except ValueError:
        assert True


def test_dfs_invalid_node():
    graph = create_test_graph()
    traversal = GraphTraversal(graph)

    try:
        traversal.dfs(99)
        assert False, "Expected ValueError"
    except ValueError:
        assert True
