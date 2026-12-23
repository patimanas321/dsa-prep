# Problem: https://neetcode.io/problems/count-connected-components/question
from __future__ import annotations


class GraphNode:
    def __init__(self, value: int) -> None:
        self.value = value
        self.neighbors: list[GraphNode] = []


class Graph:
    def __init__(self, n: int, edges: list[list[int]]) -> None:
        self.nodes = [GraphNode(node) for node in range(n)]
        for a, b in edges:
            self.nodes[a].neighbors.append(self.nodes[b])
            self.nodes[b].neighbors.append(self.nodes[a])


class Solution:
    # Time: O(V + E); extra space: O(V + E).
    # A long path can exceed Python's recursion limit.
    def countComponents(self, n: int, edges: list[list[int]]) -> int:
        graph = Graph(n, edges)
        count = 0
        visited: set[GraphNode] = set()

        def dfs(node: GraphNode) -> None:
            visited.add(node)
            for neighbor in node.neighbors:
                if neighbor not in visited:
                    dfs(neighbor)

        for node in graph.nodes:
            if node not in visited:
                count += 1
                dfs(node)

        return count


if __name__ == "__main__":
    examples = (
        (5, [[0, 1], [1, 2], [3, 4]], 2),
        (5, [[0, 1], [1, 2], [2, 3], [3, 4]], 1),
        (4, [], 4),
    )
    for n, edges, expected in examples:
        print(f"n={n}, edges={edges}: expected={expected}")
        print(f"actual={Solution().countComponents(n, edges)}")
