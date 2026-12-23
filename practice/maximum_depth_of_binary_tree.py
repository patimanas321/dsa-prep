# Problem: https://leetcode.com/problems/maximum-depth-of-binary-tree/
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
    def maxDepth(self, root: TreeNode | None) -> int:
        if not root:
            return 0
        leftSubtreeDepth = self.maxDepth(root.left)
        rightSubtreeDepth = self.maxDepth(root.right)

        return 1 + max(leftSubtreeDepth, rightSubtreeDepth)


if __name__ == "__main__":
    examples = (
        (TreeNode(3, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7))), 3),
        (TreeNode(1, None, TreeNode(2)), 2),
        (None, 0),
    )
    for root, expected in examples:
        print(f"actual={Solution().maxDepth(root)} (expected {expected})")
