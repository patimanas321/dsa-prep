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
    def diameterOfBinaryTree(self, root: TreeNode | None) -> int:
        max_diameter = 0

        def height(node: TreeNode | None) -> int:
            nonlocal max_diameter
            if node is None:
                return 0

            left_height = height(node.left)
            right_height = height(node.right)
            max_diameter = max(max_diameter, left_height + right_height)
            return 1 + max(left_height, right_height)

        height(root)
        return max_diameter



if __name__ == "__main__":
    examples = (
        (TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5)), TreeNode(3)), 3),
        (TreeNode(1, TreeNode(2)), 1),
        (None, 0),
    )
    for root, expected in examples:
        print(f"{Solution().diameterOfBinaryTree(root)} (expected {expected})")
