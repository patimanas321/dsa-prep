# Problem: https://leetcode.com/problems/balanced-binary-tree/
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
    # Time: O(n^2) upper bound; extra space: O(h) for recursion.
    def isBalanced(self, root: TreeNode | None) -> bool:
        if not root:
            return True

        leftHeight = self.height(root.left)
        rightHeight = self.height(root.right)

        if abs(leftHeight - rightHeight) > 1:
            return False

        return self.isBalanced(root.left) and self.isBalanced(root.right)

    def height(self, root: TreeNode | None) -> int:
        if not root:
            return 0

        return 1 + max(self.height(root.left), self.height(root.right))


if __name__ == "__main__":
    examples = (
        (TreeNode(3, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7))), True),
        (TreeNode(1, TreeNode(2, TreeNode(3))), False),
        (None, True),
    )
    for root, expected in examples:
        print(f"actual={Solution().isBalanced(root)} (expected {expected})")
