from src.failure_simulation.failure_simulator import NetworkFailureSimulator
import networkx as nx


def create_failure_test_graph():
    graph = nx.Graph()
    graph.add_edges_from([
        (1, 2),
        (2, 3)
    ])
    return graph


def test_node_failure_changes_components():
    graph = create_failure_test_graph()
    simulator = NetworkFailureSimulator(graph)

    result = simulator.simulate_node_failure(2)

    assert result["after"]["nodes"] == 2
    assert result["components_change"] == 1


def test_edge_failure_changes_components():
    graph = create_failure_test_graph()
    simulator = NetworkFailureSimulator(graph)

    result = simulator.simulate_edge_failure(2, 3)

    assert result["after"]["edges"] == 1
    assert result["components_change"] == 1


def test_invalid_node_failure():
    graph = create_failure_test_graph()
    simulator = NetworkFailureSimulator(graph)

    import pytest

    with pytest.raises(ValueError):
        simulator.simulate_node_failure(99)


def test_invalid_edge_failure():
    graph = create_failure_test_graph()
    simulator = NetworkFailureSimulator(graph)

    import pytest

    with pytest.raises(ValueError):
        simulator.simulate_edge_failure(1, 3)

def test_compare_multiple_failure_scenarios():
    graph = create_failure_test_graph()
    simulator = NetworkFailureSimulator(graph)

    scenarios = [
        {
            "type": "node",
            "name": "Router 2 Failure",
            "node": 2
        },
        {
            "type": "edge",
            "name": "Link 1-2 Failure",
            "source": 1,
            "destination": 2
        }
    ]

    results = simulator.compare_failure_scenarios(scenarios)

    assert len(results) == 2
    assert results[0]["scenario"] == "Router 2 Failure"
    assert results[0]["components_change"] == 1
    assert results[1]["scenario"] == "Link 1-2 Failure"
    assert results[1]["components_change"] == 1


def test_compare_scenarios_largest_component_change():
    graph = create_failure_test_graph()
    simulator = NetworkFailureSimulator(graph)

    scenarios = [
        {
            "type": "node",
            "name": "Router 2 Failure",
            "node": 2
        }
    ]

    results = simulator.compare_failure_scenarios(scenarios)

    assert results[0]["before"]["largest_component"] == 3
    assert results[0]["after"]["largest_component"] == 1
    assert results[0]["largest_component_change"] == -2


def test_compare_scenarios_invalid_type():
    graph = create_failure_test_graph()
    simulator = NetworkFailureSimulator(graph)

    scenarios = [
        {
            "type": "invalid",
            "name": "Invalid Scenario"
        }
    ]

    import pytest

    with pytest.raises(ValueError):
        simulator.compare_failure_scenarios(scenarios)
