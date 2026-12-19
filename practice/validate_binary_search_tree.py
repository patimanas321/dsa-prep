# Problem: https://leetcode.com/problems/validate-binary-search-tree/
from __future__ import annotations
from cmath import inf
from typing import Optional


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
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        return self.isValid(root, -inf, inf)

    def isValid(self, root, left, right):
        if not root:
            return True

        if root.val <= left or root.val >= right:
            return False

        isLeftValid = self.isValid(root.left, left, root.val)
        isRightValid = self.isValid(root.right, root.val, right)

        return isLeftValid and isRightValid



if __name__ == "__main__":
    # Expected output: True, then False
    valid_root = TreeNode(2, TreeNode(1), TreeNode(3))
    invalid_root = TreeNode(
        5,
        TreeNode(1),
        TreeNode(4, TreeNode(3), TreeNode(6)),
    )
    print(Solution().isValidBST(valid_root))
    print(Solution().isValidBST(invalid_root))
