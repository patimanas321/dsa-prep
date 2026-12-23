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
        if not root:
            return root

        if key > root.val:
            root.right = self.deleteNode(root.right, key)
        elif key < root.val:
            root.left = self.deleteNode(root.left, key)
        else:
            if not root.left:
                return root.right
            elif not root.right:
                return root.left

            cur = root.right
            while cur.left:
                cur = cur.left
            root.val = cur.val
            root.right = self.deleteNode(root.right, root.val)

        return root


if __name__ == "__main__":
    root = TreeNode(5, TreeNode(3), TreeNode(8, TreeNode(6), TreeNode(9)))
    root = Solution().deleteNode(root, 5)
    print(f"root={root.val if root else None} (expected 6)")
