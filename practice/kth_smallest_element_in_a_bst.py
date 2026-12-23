# Problem: https://leetcode.com/problems/kth-smallest-element-in-a-bst/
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
    # Time: O(h + k); extra space: O(h) for recursion.
    def kthSmallest(self, root: TreeNode | None, k: int) -> int:
        self.remaining = k

        result = self.inorder(root)
        if result is None:
            raise ValueError("k must identify a node in the tree")
        return result

    def inorder(self, root: TreeNode | None) -> int | None:
        if not root:
            return None

        # Process left
        leftResult = self.inorder(root.left)
        if leftResult is not None:  # zero is also a valid answer
            return leftResult

        # Process root
        self.remaining = self.remaining - 1
        if self.remaining == 0:
            return root.val

        #  Process right
        return self.inorder(root.right)


if __name__ == "__main__":
    root = TreeNode(3, TreeNode(1, None, TreeNode(2)), TreeNode(4))
    for k, expected in ((1, 1), (2, 2), (4, 4)):
        print(f"k={k}: actual={Solution().kthSmallest(root, k)} (expected {expected})")
