# Problem: https://leetcode.com/problems/invert-binary-tree/
from __future__ import annotations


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
    # Time: O(n); extra space: O(h) for the recursion stack.
    def invertTree(self, root: TreeNode | None) -> TreeNode | None:
        if not root:
            return None

        leftSubTree = root.left
        rightSubTree = root.right

        root.left = rightSubTree
        root.right = leftSubTree

        if leftSubTree:
            self.invertTree(leftSubTree)
        if rightSubTree:
            self.invertTree(rightSubTree)

        return root


if __name__ == "__main__":
    root = TreeNode(2, TreeNode(1), TreeNode(3))
    Solution().invertTree(root)
    print(f"left={root.left.val if root.left else None}, right={root.right.val if root.right else None}")
    print("expected: left=3, right=1")
