from __future__ import annotations

import unittest

from practice.construct_binary_tree_from_preorder_and_inorder_traversal import Solution, TreeNode


def tree_shape(root: TreeNode | None) -> tuple | None:
    if root is None:
        return None
    return root.val, tree_shape(root.left), tree_shape(root.right)


class ConstructBinaryTreeTests(unittest.TestCase):
    def test_example(self) -> None:
        root = Solution().buildTree([3, 9, 20, 15, 7], [9, 3, 15, 20, 7])
        self.assertEqual(
            tree_shape(root),
            (3, (9, None, None), (20, (15, None, None), (7, None, None))),
        )

    def test_empty_and_single_node(self) -> None:
        self.assertIsNone(Solution().buildTree([], []))
        self.assertEqual(tree_shape(Solution().buildTree([-1], [-1])), (-1, None, None))

    def test_skewed_trees(self) -> None:
        solution = Solution()
        self.assertEqual(
            tree_shape(solution.buildTree([1, 2, 3], [3, 2, 1])),
            (1, (2, (3, None, None), None), None),
        )
        self.assertEqual(
            tree_shape(solution.buildTree([1, 2, 3], [1, 2, 3])),
            (1, None, (2, None, (3, None, None))),
        )

    def test_asymmetric_tree(self) -> None:
        root = Solution().buildTree([1, 2, 3, 4], [2, 3, 1, 4])
        self.assertEqual(tree_shape(root), (1, (2, None, (3, None, None)), (4, None, None)))


if __name__ == "__main__":
    unittest.main()
