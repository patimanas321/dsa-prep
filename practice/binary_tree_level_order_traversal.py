# Problem: https://leetcode.com/problems/binary-tree-level-order-traversal/
from __future__ import annotations

from collections import deque


class TreeNode:
    def __init__(
        self,
        val: int = 0,
        left: TreeNode | None = None,
        right: TreeNode | None = None,
    ) -> None:
        self.val = val
        self.left = left
        self.right = right


class Solution:
    # Time: O(n); extra space: O(w), excluding output.
    def levelOrder(self, root: TreeNode | None) -> list[list[int]]:
        res = []

        q: deque[TreeNode | None] = deque()
        q.append(root)

        while q:
            length = len(q)
            level = []
            for _ in range(length):
                node = q.popleft()
                if node:
                    level.append(node.val)
                    q.append(node.left)
                    q.append(node.right)
            if level:
                res.append(level)

        return res


class SolutionNewQueue:
    # Time: O(n); extra space: O(w), excluding output.
    def levelOrder(self, root: TreeNode | None) -> list[list[int]]:
        if not root:
            return []

        res = []
        q = deque([root])

        while q:
            level = []
            newQueue = deque()

            while q:
                node = q.popleft()
                level.append(node.val)
                if node.left:
                    newQueue.append(node.left)
                if node.right:
                    newQueue.append(node.right)

            res.append(level)
            q = newQueue

        return res


if __name__ == "__main__":
    root = TreeNode(3, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7)))
    expected = [[3], [9, 20], [15, 7]]
    for solution in (Solution(), SolutionNewQueue()):
        print(f"{type(solution).__name__}: {solution.levelOrder(root)} (expected {expected})")
