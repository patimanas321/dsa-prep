# Problem: https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal/
#
# 1. Pick the root from preorder and create its node.
# 2. Find the root in inorder; its index gives the left subtree size.
# 3. Split both traversals into left and right subtrees, excluding the root.
# 4. Recursively build and attach the left and right subtrees.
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
    # Time: O(n^2) worst case; extra space: O(n^2) worst case due to slices.
    def buildTree(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:
        if not inorder or not preorder:
            return None

        rootVal = preorder[0]
        root = TreeNode(rootVal)

        mid = inorder.index(rootVal)

        (leftInorder, rightInorder) = (inorder[0:mid], inorder[mid + 1:])
        (leftPreOrder, rightPreOrder) = (preorder[1:mid + 1], preorder[mid + 1:])
        print("leftInorder", leftInorder, "rightInorder", rightInorder)
        print("leftPreOrder", leftPreOrder, "rightPreOrder", rightPreOrder)

        root.left = self.buildTree(leftPreOrder, leftInorder)
        root.right = self.buildTree(rightPreOrder, rightInorder)

        return root


if __name__ == "__main__":
    root = Solution().buildTree([3, 9, 20, 15, 7], [9, 3, 15, 20, 7])
    print(f"root={root.val if root else None} (expected 3)")
    print(f"left={root.left.val if root and root.left else None} (expected 9)")
    print(f"right={root.right.val if root and root.right else None} (expected 20)")
