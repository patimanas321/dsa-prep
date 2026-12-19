# Problem: https://leetcode.com/problems/subtree-of-another-tree/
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
    def isSubtree(
        self, root: TreeNode | None, subRoot: TreeNode | None
    ) -> bool:
        if subRoot is None:
            return True
        if root is None:
            return False

        if self._is_same_tree(root, subRoot):
            return True

        return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)

    def _is_same_tree(
        self, first: TreeNode | None, second: TreeNode | None
    ) -> bool:
        if first is None or second is None:
            return first is second

        return (
            first.val == second.val
            and self._is_same_tree(first.left, second.left)
            and self._is_same_tree(first.right, second.right)
        )


if __name__ == "__main__":
    root = TreeNode(3, TreeNode(4, TreeNode(1), TreeNode(2)), TreeNode(5))
    sub_root = TreeNode(4, TreeNode(1), TreeNode(2))
    invalid_root = TreeNode(
        3,
        TreeNode(4, TreeNode(1), TreeNode(2, TreeNode(0))),
        TreeNode(5),
    )

    # Expected output: True, then False
    print(Solution().isSubtree(root, sub_root))
    print(Solution().isSubtree(invalid_root, sub_root))
