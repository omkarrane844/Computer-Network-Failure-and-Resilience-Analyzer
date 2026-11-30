
from collections import deque


class ShortestPathFinder:

    def __init__(self, graph):
        self.graph = graph

    def find_shortest_path(self, source, destination):

        if source not in self.graph:
            raise ValueError(f"Source node {source} not found.")

        if destination not in self.graph:
            raise ValueError(
                f"Destination node {destination} not found."
            )

        queue = deque([source])

        visited = {source}

        parent = {source: None}

        while queue:

            current = queue.popleft()

            if current == destination:
                break

            for neighbor in self.graph.neighbors(current):

                if neighbor not in visited:

                    visited.add(neighbor)
                    parent[neighbor] = current
                    queue.append(neighbor)

        if destination not in parent:
            return None

        path = []
        current = destination

        while current is not None:
            path.append(current)
            current = parent[current]

        path.reverse()

        return path

    def get_path_information(self, source, destination):

        path = self.find_shortest_path(source, destination)

        if path is None:

            print("No path exists between these nodes.")

            return None

        hops = len(path) - 1

        print("\n===== SHORTEST PATH RESULTS =====")

        print("Source Node:", source)
        print("Destination Node:", destination)

        print("Shortest Path:", path)

        print("Total Nodes in Path:", len(path))

        print("Total Links (Hops):", hops)

        print("=================================")

        return {
            "source": source,
            "destination": destination,
            "path": path,
            "total_nodes": len(path),
            "total_hops": hops
        }
