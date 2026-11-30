
import streamlit as st
import networkx as nx
import matplotlib.pyplot as plt

from src.topology.dataset_loader import NetworkDatasetLoader
from src.traversal.graph_traversal import GraphTraversal
from src.connectivity.connectivity_analyzer import ConnectivityAnalyzer
from src.connectivity.shortest_path import ShortestPathFinder
from src.connectivity.critical_points import CriticalPointAnalyzer
from src.connectivity.performance_comparator import PerformanceComparator
from src.failure_simulation.failure_simulator import NetworkFailureSimulator


# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="Network Resilience Analyzer",
    page_icon="🌐",
    layout="wide"
)

st.title("🌐 Computer Network Failure and Resilience Analyzer")

st.markdown(
    "Analyze network connectivity, simulate failures "
    "and evaluate network resilience."
)

DATASET_PATH = "data/processed/as20000102.txt"


# ---------------- LOAD DATASET ----------------

@st.cache_resource
def load_network():

    loader = NetworkDatasetLoader(DATASET_PATH)
    return loader.load_dataset()


try:
    graph = load_network()

except Exception as error:
    st.error(f"Dataset loading failed: {error}")
    st.stop()


# ---------------- SIDEBAR ----------------

st.sidebar.title("Network Analyzer")

st.sidebar.success("Dataset Loaded Successfully")

st.sidebar.write("Dataset: AS-20000102")
st.sidebar.write("Network: Undirected")

selected_page = st.sidebar.radio(
    "Select Analysis",
    [
        "Network Overview",
        "Network Visualization",
        "BFS and DFS Traversal",
        "Shortest Path",
        "Failure Simulation",
        "Resilience Scenario Comparison",
        "Critical Points",
        "Performance Analysis"
    ]
)


# ---------------- NETWORK OVERVIEW ----------------

if selected_page == "Network Overview":

    st.header("Network Overview")

    info = ConnectivityAnalyzer(graph).get_connectivity_report()

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Nodes", graph.number_of_nodes())
    col2.metric("Total Edges", graph.number_of_edges())
    col3.metric("Components", info["total_components"])
    col4.metric("Isolated Devices", info["isolated_devices"])

    st.divider()

    if nx.is_connected(graph):
        st.success("The network is fully connected.")
    else:
        st.warning("The network contains disconnected components.")

    st.subheader("Network Information")

    st.write("Network Type: Undirected Graph")
    st.write("Connected:", nx.is_connected(graph))
    st.write("Number of Components:", info["total_components"])

    st.subheader("Component Sizes")

    st.bar_chart(info["component_sizes"])


# ---------------- NETWORK VISUALIZATION ----------------

elif selected_page == "Network Visualization":

    st.header("Network Topology Visualization")

    max_nodes = st.slider(
        "Select number of nodes to visualize",
        min_value=20,
        max_value=300,
        value=100,
        step=20
    )

    if st.button("Generate Network Graph"):

        start = next(iter(graph.nodes()))

        visited = {start}
        queue = [start]

        while queue and len(visited) < max_nodes:

            current = queue.pop(0)

            for neighbor in graph.neighbors(current):

                if neighbor not in visited:

                    visited.add(neighbor)
                    queue.append(neighbor)

                    if len(visited) >= max_nodes:
                        break

        subgraph = graph.subgraph(visited).copy()

        positions = nx.spring_layout(
            subgraph,
            seed=42
        )

        fig, ax = plt.subplots(figsize=(12, 8))

        nx.draw_networkx(
            subgraph,
            positions,
            node_size=35,
            font_size=5,
            with_labels=False,
            ax=ax
        )

        ax.set_title("Network Topology")
        ax.axis("off")

        st.pyplot(fig)
        plt.close(fig)

        st.success(
            f"Displaying {subgraph.number_of_nodes()} nodes "
            f"and {subgraph.number_of_edges()} edges."
        )

# ---------------- BFS AND DFS TRAVERSAL ----------------

elif selected_page == "BFS and DFS Traversal":

    st.header("BFS and DFS Graph Traversal")

    st.write(
        "Explore network nodes using Breadth First Search "
        "and Depth First Search."
    )

    nodes = sorted(graph.nodes())

    start_node = st.selectbox(
        "Select Starting Node",
        nodes,
        key="traversal_start_node"
    )

    if st.button("Run BFS and DFS"):

        traversal = GraphTraversal(graph)

        bfs_result = traversal.bfs(start_node)
        dfs_result = traversal.dfs(start_node)

        st.subheader("BFS Results")

        st.metric("Total Nodes Visited", len(bfs_result))

        st.write("First 20 Nodes:")
        st.code(str(bfs_result[:20]))

        st.subheader("DFS Results")

        st.metric("Total Nodes Visited", len(dfs_result))

        st.write("First 20 Nodes:")
        st.code(str(dfs_result[:20]))

        st.success("BFS and DFS executed successfully!")

# ---------------- SHORTEST PATH ----------------

elif selected_page == "Shortest Path":

    st.header("Find Shortest Path")

    nodes = sorted(graph.nodes())

    col1, col2 = st.columns(2)

    with col1:
        source = st.selectbox(
            "Select Source Node",
            nodes,
            index=0
        )

    with col2:
        destination = st.selectbox(
            "Select Destination Node",
            nodes,
            index=min(100, len(nodes) - 1)
        )

    if st.button("Find Shortest Path"):

        finder = ShortestPathFinder(graph)

        path = finder.find_shortest_path(
            source,
            destination
        )

        if path is None:

            st.error("No path exists between these nodes.")

        else:

            st.success("Shortest path found!")

            st.metric("Total Hops", len(path) - 1)

            st.write("Path:")
            st.code(" → ".join(map(str, path)))


# ---------------- FAILURE SIMULATION ----------------

elif selected_page == "Failure Simulation":

    st.header("Network Failure Simulation")

    failure_type = st.radio(
        "Select Failure Type",
        ["Node Failure", "Edge Failure"],
        horizontal=True
    )

    simulator = NetworkFailureSimulator(graph)

    if failure_type == "Node Failure":

        node = st.selectbox(
            "Select Node to Fail",
            sorted(graph.nodes())
        )

        if st.button("Simulate Node Failure"):

            result = simulator.simulate_node_failure(node)

            st.subheader("Before Failure")
            col1, col2, col3 = st.columns(3)

            col1.metric("Nodes", result["before"]["nodes"])
            col2.metric("Edges", result["before"]["edges"])
            col3.metric("Components", result["before"]["components"])

            st.subheader("After Failure")

            col1, col2, col3 = st.columns(3)

            col1.metric("Nodes", result["after"]["nodes"])
            col2.metric("Edges", result["after"]["edges"])
            col3.metric("Components", result["after"]["components"])

            if result["after"]["components"] > result["before"]["components"]:
                st.error("Network connectivity has decreased!")
            else:
                st.success("Network remains connected.")

    else:

        col1, col2 = st.columns(2)

        with col1:
            source = st.number_input(
                "First Node",
                min_value=0,
                value=0,
                step=1
            )

        with col2:
            destination = st.number_input(
                "Second Node",
                min_value=0,
                value=100,
                step=1
            )

        if st.button("Simulate Link Failure"):

            if not graph.has_edge(source, destination):

                st.error("The selected link does not exist.")

            else:

                result = simulator.simulate_edge_failure(
                    source,
                    destination
                )

                st.subheader("Before Failure")
                st.write(result["before"])

                st.subheader("After Failure")
                st.write(result["after"])

                if result["after"]["components"] > result["before"]["components"]:
                    st.error("Network has become disconnected!")
                else:
                    st.success("Network remains connected.")


# ---------------- RESILIENCE SCENARIO COMPARISON ----------------

elif selected_page == "Resilience Scenario Comparison":

    st.header("Resilience Scenario Comparison")

    st.write(
        "Compare the impact of multiple router and network link failures "
        "on network connectivity."
    )

    simulator = NetworkFailureSimulator(graph)

    st.subheader("Select Router Failures")

    selected_nodes = st.multiselect(
        "Select one or more routers",
        sorted(graph.nodes())
    )

    st.subheader("Select Network Link Failures")

    available_edges = list(graph.edges())

    selected_edges = st.multiselect(
        "Select one or more network links",
        available_edges,
        format_func=lambda edge: f"{edge[0]} - {edge[1]}"
    )

    if st.button("Compare Failure Scenarios"):

        scenarios = []

        for node in selected_nodes:
            scenarios.append({
                "type": "node",
                "name": f"Router {node} Failure",
                "node": node
            })

        for source, destination in selected_edges:
            scenarios.append({
                "type": "edge",
                "name": f"Link {source}-{destination} Failure",
                "source": source,
                "destination": destination
            })

        if not scenarios:

            st.warning("Please select at least one router or network link.")

        else:

            with st.spinner("Comparing failure scenarios..."):

                results = simulator.compare_failure_scenarios(scenarios)

            st.success(
                f"Successfully compared {len(results)} failure scenarios!"
            )

            st.subheader("Scenario Comparison Results")

            comparison_data = []

            for result in results:

                comparison_data.append({
                    "Scenario": result["scenario"],
                    "Failure": result["failure"],
                    "Components Before": result["before"]["components"],
                    "Components After": result["after"]["components"],
                    "Component Change": result["components_change"],
                    "Largest Component Before": result["before"]["largest_component"],
                    "Largest Component After": result["after"]["largest_component"],
                    "Largest Component Change": result["largest_component_change"]
                })

            st.dataframe(
                comparison_data,
                use_container_width=True
            )

            st.subheader("Network Resilience Summary")

            for result in results:

                with st.expander(result["scenario"]):

                    col1, col2, col3 = st.columns(3)

                    col1.metric(
                        "Components After",
                        result["after"]["components"],
                        delta=result["components_change"]
                    )

                    col2.metric(
                        "Largest Component",
                        result["after"]["largest_component"],
                        delta=result["largest_component_change"]
                    )

                    col3.metric(
                        "Network Connected",
                        "Yes" if result["after"]["is_connected"] else "No"
                    )

                    st.write("Failure:", result["failure"])

# ---------------- CRITICAL POINTS ----------------

elif selected_page == "Critical Points":

    st.header("Critical Routers and Links")

    st.write(
        "Identify articulation points and bridges "
        "using Tarjan's algorithm."
    )

    if st.button("Analyze Critical Points"):

        with st.spinner("Analyzing network..."):

            analyzer = CriticalPointAnalyzer(graph)

            result = analyzer.display_report()

            st.session_state["critical_result"] = result

    if "critical_result" in st.session_state:

        result = st.session_state["critical_result"]

        col1, col2 = st.columns(2)

        col1.metric(
            "Articulation Points",
            result["total_articulation_points"]
        )

        col2.metric(
            "Bridges",
            result["total_bridges"]
        )

        st.subheader("Critical Routers")

        st.write(result["articulation_points"][:100])

        st.subheader("Critical Links")

        st.write(result["bridges"][:100])


# ---------------- PERFORMANCE ANALYSIS ----------------

elif selected_page == "Performance Analysis":

    st.header("Algorithm Performance Comparison")

    st.write(
        "Compare Tarjan's algorithm with repeated graph traversal."
    )

    test_size = st.slider(
        "Select test graph size",
        min_value=50,
        max_value=300,
        value=300,
        step=50
    )

    if st.button("Run Performance Comparison"):

        with st.spinner("Running both algorithms..."):

            comparator = PerformanceComparator(graph)

            result = comparator.compare_performance(
                max_nodes=test_size
            )

            st.session_state["performance_result"] = result

    if "performance_result" in st.session_state:

        result = st.session_state["performance_result"]

        st.subheader("Execution Time")

        st.metric(
            "Tarjan Time",
            f"{result['tarjan_time']:.6f} seconds"
        )

        st.metric(
            "Repeated Traversal Time",
            f"{result['repeated_time']:.6f} seconds"
        )

        st.subheader("Correctness Verification")

        st.write(
            "Articulation Points Match:",
            result["articulation_match"]
        )

        st.write(
            "Bridges Match:",
            result["bridge_match"]
        )

        if (
            result["articulation_match"]
            and result["bridge_match"]
        ):
            st.success("Both algorithms produced matching results.")
        else:
            st.error("Algorithm results do not match.")


# ---------------- FOOTER ----------------

st.divider()

st.caption(
    "Computer Network Failure and Resilience Analyzer | "
    "Python | NetworkX | Streamlit"
)
