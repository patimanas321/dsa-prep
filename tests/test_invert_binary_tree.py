from __future__ import annotations

import unittest

from practice.invert_binary_tree import Solution, TreeNode


def tree_shape(root: TreeNode | None) -> tuple | None:
    if root is None:
        return None
    return root.val, tree_shape(root.left), tree_shape(root.right)


class InvertBinaryTreeTests(unittest.TestCase):
    def test_empty_and_single_node(self) -> None:
        self.assertIsNone(Solution().invertTree(None))
        root = TreeNode(1)
        self.assertIs(Solution().invertTree(root), root)
        self.assertEqual(tree_shape(root), (1, None, None))

    def test_example(self) -> None:
        root = TreeNode(
            4,
            TreeNode(2, TreeNode(1), TreeNode(3)),
            TreeNode(7, TreeNode(6), TreeNode(9)),
        )
        self.assertIs(Solution().invertTree(root), root)
        self.assertEqual(
            tree_shape(root),
            (4, (7, (9, None, None), (6, None, None)), (2, (3, None, None), (1, None, None))),
        )

    def test_asymmetric_tree_and_double_inversion(self) -> None:
        root = TreeNode(1, TreeNode(2, None, TreeNode(3)), TreeNode(4))
        original = tree_shape(root)
        solution = Solution()
        solution.invertTree(root)
        self.assertEqual(tree_shape(root), (1, (4, None, None), (2, (3, None, None), None)))
        solution.invertTree(root)
        self.assertEqual(tree_shape(root), original)


if __name__ == "__main__":
    unittest.main()
