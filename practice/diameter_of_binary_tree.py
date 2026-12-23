# Problem: https://leetcode.com/problems/diameter-of-binary-tree/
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
    def diameterOfBinaryTree(self, root: TreeNode | None) -> int:
        maxDiameter = 0

        def maxHeight(root: TreeNode | None) -> int:
            nonlocal maxDiameter
            if not root:
                return 0

            leftSubtreeHeight = maxHeight(root.left)
            rightSubtreeHeight = maxHeight(root.right)

            maxDiameter = max(maxDiameter, leftSubtreeHeight + rightSubtreeHeight)
            return 1 + max(leftSubtreeHeight, rightSubtreeHeight)

        maxHeight(root)
        return maxDiameter

if __name__ == "__main__":
    examples = (
        (TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5)), TreeNode(3)), 3),
        (TreeNode(1, TreeNode(2)), 1),
        (None, 0),
    )
    for root, expected in examples:
        print(f"{Solution().diameterOfBinaryTree(root)} (expected {expected})")
