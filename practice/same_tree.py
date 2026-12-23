# Problem: https://leetcode.com/problems/same-tree/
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
    # Time: O(min(n, m) + 1); extra space: O(h) for recursion.
    def isSameTree(self, p: TreeNode | None, q: TreeNode | None) -> bool:
        if not p and not q:      # both empty
            return True
        if not p or not q:       # one empty
            return False
        if p.val != q.val:       # values are not equal
            return False
        return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)


if __name__ == "__main__":
    examples = (
        (TreeNode(1, TreeNode(2), TreeNode(3)), TreeNode(1, TreeNode(2), TreeNode(3)), True),
        (TreeNode(1, TreeNode(2)), TreeNode(1, None, TreeNode(2)), False),
        (None, None, True),
    )
    for p, q, expected in examples:
        print(f"actual={Solution().isSameTree(p, q)} (expected {expected})")
