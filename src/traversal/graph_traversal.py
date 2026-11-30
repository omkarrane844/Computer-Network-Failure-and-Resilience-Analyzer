
from collections import deque


class GraphTraversal:

    def __init__(self, graph):
        self.graph = graph

    # Breadth First Search
    def bfs(self, start_node):

        if start_node not in self.graph:
            raise ValueError("Starting node does not exist.")

        visited = set()
        queue = deque([start_node])
        traversal_order = []

        visited.add(start_node)

        while queue:

            current_node = queue.popleft()
            traversal_order.append(current_node)

            for neighbor in self.graph.neighbors(current_node):

                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)

        return traversal_order

    # Depth First Search
    def dfs(self, start_node):

        if start_node not in self.graph:
            raise ValueError("Starting node does not exist.")

        visited = set()
        stack = [start_node]
        traversal_order = []

        while stack:

            current_node = stack.pop()

            if current_node not in visited:

                visited.add(current_node)
                traversal_order.append(current_node)

                for neighbor in self.graph.neighbors(current_node):

                    if neighbor not in visited:
                        stack.append(neighbor)

        return traversal_order
