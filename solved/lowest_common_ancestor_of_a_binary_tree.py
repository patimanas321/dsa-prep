# Problem: https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree/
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
    def lowestCommonAncestor(
        self, root: TreeNode | None, p: TreeNode, q: TreeNode
    ) -> TreeNode | None:
        # An empty branch cannot contain either target.
        if root is None:
            return None

        # Return a target so its parent can see that this subtree found it.
        if root is p or root is q:
            return root

        # Search both subtrees because this is not necessarily a BST.
        left_result = self.lowestCommonAncestor(root.left, p, q)
        right_result = self.lowestCommonAncestor(root.right, p, q)

        # Results from both sides meet here, making this node the LCA.
        if left_result is not None and right_result is not None:
            return root

        # Otherwise, pass the result from the side that found a target upward.
        if left_result is not None:
            return left_result

        return right_result


if __name__ == "__main__":
    p = TreeNode(5, TreeNode(6), TreeNode(2, TreeNode(7), TreeNode(4)))
    q = TreeNode(1, TreeNode(0), TreeNode(8))
    root = TreeNode(3, p, q)

    ancestor = Solution().lowestCommonAncestor(root, p, q)
    print(ancestor.val if ancestor is not None else None)
