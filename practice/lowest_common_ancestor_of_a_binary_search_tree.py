# Problem: https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree/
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
    # Time: O(h); extra space: O(h) for the recursion stack.
    def lowestCommonAncestor(
        self, root: TreeNode | None, p: TreeNode, q: TreeNode
    ) -> TreeNode | None:
        if root is None:
            return None

        if root is p or root is q:
            return root

        # Unlike a general binary tree, a BST lets us discard one subtree.
        if p.val < root.val and q.val < root.val:
            return self.lowestCommonAncestor(root.left, p, q)
        if p.val > root.val and q.val > root.val:
            return self.lowestCommonAncestor(root.right, p, q)

        # The targets split across the two sides, so root is their lowest common ancestor.
        return root


if __name__ == "__main__":
    node4 = TreeNode(4)
    p = TreeNode(2, TreeNode(0), node4)
    q = TreeNode(8, TreeNode(7), TreeNode(9))
    root = TreeNode(6, p, q)

    ancestor = Solution().lowestCommonAncestor(root, p, q)
    print(f"actual={ancestor.val if ancestor else None} (expected 6)")
    ancestor = Solution().lowestCommonAncestor(root, p, node4)
    print(f"actual={ancestor.val if ancestor else None} (expected 2)")
