# Problem: https://leetcode.com/problems/delete-node-in-a-bst/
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
    def deleteNode(self, root: TreeNode | None, key: int) -> TreeNode | None:
        if root is None:
            return None

        if key < root.val:
            root.left = self.deleteNode(root.left, key)
        elif key > root.val:
            root.right = self.deleteNode(root.right, key)
        elif root.left is None:
            return root.right
        elif root.right is None:
            return root.left
        else:
            successor = root.right
            while successor.left is not None:
                successor = successor.left
            root.val = successor.val
            root.right = self.deleteNode(root.right, successor.val)

        return root


if __name__ == "__main__":
    root = TreeNode(5, TreeNode(3), TreeNode(8, TreeNode(6), TreeNode(9)))
    root = Solution().deleteNode(root, 5)
    print(f"root={root.val if root else None} (expected 6)")
