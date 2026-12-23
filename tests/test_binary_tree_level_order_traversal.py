from __future__ import annotations

import unittest

from practice.binary_tree_level_order_traversal import Solution, SolutionNewQueue, TreeNode


class BinaryTreeLevelOrderTraversalTests(unittest.TestCase):
    def assert_levels(self, root: TreeNode | None, expected: list[list[int]]) -> None:
        for solution_class in (Solution, SolutionNewQueue):
            with self.subTest(solution=solution_class.__name__):
                self.assertEqual(solution_class().levelOrder(root), expected)

    def test_examples(self) -> None:
        root = TreeNode(3, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7)))
        self.assert_levels(root, [[3], [9, 20], [15, 7]])
        self.assert_levels(TreeNode(1), [[1]])
        self.assert_levels(None, [])

    def test_skewed_and_asymmetric_trees(self) -> None:
        self.assert_levels(TreeNode(1, TreeNode(2, TreeNode(3))), [[1], [2], [3]])
        root = TreeNode(1, TreeNode(2, None, TreeNode(4)), TreeNode(3, TreeNode(5)))
        self.assert_levels(root, [[1], [2, 3], [4, 5]])

    def test_zero_and_duplicate_values(self) -> None:
        root = TreeNode(0, TreeNode(0, TreeNode(1)), TreeNode(0, None, TreeNode(1)))
        self.assert_levels(root, [[0], [0, 0], [1, 1]])


if __name__ == "__main__":
    unittest.main()
