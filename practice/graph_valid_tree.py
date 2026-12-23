# Problem: https://neetcode.io/problems/valid-tree/question
#
# Build the undirected graph and run DFS from one node.
# A visited neighbor is expected if it is the current node's parent.
# Any other visited neighbor means there is a cycle.
# The graph is a valid tree only if there is no cycle and every node is visited.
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
    def validTree(self, n: int, edges: list[list[int]]) -> bool:
        graph = Graph(n, edges)
        visited: set[GraphNode] = set()

        def dfs(node: GraphNode, parent: GraphNode | None) -> bool:
            visited.add(node)
            for neighbor in node.neighbors:
                if neighbor is parent:
                    continue
                if neighbor in visited:
                    return False
                if not dfs(neighbor, node):
                    return False
            return True

        return dfs(graph.nodes[0], None) and len(visited) == n


if __name__ == "__main__":
    examples = (
        (5, [[0, 1], [0, 2], [0, 3], [1, 4]], True),
        (5, [[0, 1], [1, 2], [2, 3], [1, 3], [1, 4]], False),
        (1, [], True),
    )
    for n, edges, expected in examples:
        print(f"n={n}, edges={edges}: expected={expected}")
        print(f"actual={Solution().validTree(n, edges)}")
