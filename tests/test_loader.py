
import pytest

from src.topology.dataset_loader import NetworkDatasetLoader


def test_dataset_loading(tmp_path):
    dataset = tmp_path / "test_network.txt"
    dataset.write_text("1 2\n2 3\n3 1\n")

    loader = NetworkDatasetLoader(dataset)
    graph = loader.load_dataset()

    assert graph.number_of_nodes() == 3
    assert graph.number_of_edges() == 3
    assert not graph.is_directed()


def test_network_information(tmp_path):
    dataset = tmp_path / "test_network.txt"
    dataset.write_text("1 2\n2 3\n")

    loader = NetworkDatasetLoader(dataset)
    loader.load_dataset()

    info = loader.get_network_info()

    assert info["nodes"] == 3
    assert info["edges"] == 2
    assert info["connected"] is True
    assert info["components"] == 1


def test_missing_dataset():
    loader = NetworkDatasetLoader("missing_dataset.txt")

    with pytest.raises(FileNotFoundError):
        loader.load_dataset()


def test_get_info_before_loading():
    loader = NetworkDatasetLoader("test.txt")

    with pytest.raises(ValueError):
        loader.get_network_info()
