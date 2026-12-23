import unittest

from practice.maximum_depth_of_binary_tree import Solution, TreeNode


class MaximumDepthOfBinaryTreeTests(unittest.TestCase):
    def test_examples(self) -> None:
        root = TreeNode(3, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7)))
        self.assertEqual(Solution().maxDepth(root), 3)
        self.assertEqual(Solution().maxDepth(TreeNode(1, None, TreeNode(2))), 2)

    def test_empty_and_single_node(self) -> None:
        self.assertEqual(Solution().maxDepth(None), 0)
        self.assertEqual(Solution().maxDepth(TreeNode(0)), 1)

    def test_skewed_and_asymmetric_trees(self) -> None:
        self.assertEqual(Solution().maxDepth(TreeNode(1, TreeNode(2, TreeNode(3)))), 3)
        root = TreeNode(1, TreeNode(2), TreeNode(3, None, TreeNode(4, TreeNode(5))))
        self.assertEqual(Solution().maxDepth(root), 4)


if __name__ == "__main__":
    unittest.main()
