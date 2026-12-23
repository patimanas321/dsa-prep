# Problem: https://leetcode.com/problems/clone-graph/
#
# Map each original node to its copy, creating copies as needed.
# Connect each copy to its copied neighbors, then mark the original visited.
# DFS visits each unvisited neighbor, so cycles reuse existing copies.
from __future__ import annotations


class Node:
    def __init__(self, val: int = 0, neighbors: list[Node] | None = None) -> None:
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []


class Solution:
    # Time: O(V + E); extra space: O(V), excluding the cloned graph.
    def cloneGraph(self, node: Node | None) -> Node | None:
        if node is None:
            return None

        nodeMap: dict[Node, Node] = {}
        visited: set[Node] = set()

        def getOrCreateNode(node: Node) -> Node:
            if node not in nodeMap:
                nodeMap[node] = Node(node.val)
            return nodeMap[node]

        def dfs(node: Node) -> None:
            if node in visited:
                return

            newNode = getOrCreateNode(node)
            newNeighbors = []
            for neighbor in node.neighbors:
                newNeighbors.append(getOrCreateNode(neighbor))

            newNode.neighbors = newNeighbors
            visited.add(node)

            for neighbor in node.neighbors:
                dfs(neighbor)

        dfs(node)
        return getOrCreateNode(node)


if __name__ == "__main__":
    first = Node(1)
    second = Node(2)
    first.neighbors = [second]
    second.neighbors = [first]

    cloned = Solution().cloneGraph(first)
    print(f"node={cloned.val if cloned else None} (expected 1)")
    print(f"neighbor={cloned.neighbors[0].val if cloned else None} (expected 2)")
