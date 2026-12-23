import unittest

from practice.balanced_binary_tree import Solution, TreeNode


class BalancedBinaryTreeTests(unittest.TestCase):
    def test_empty_and_single_node(self) -> None:
        self.assertTrue(Solution().isBalanced(None))
        self.assertTrue(Solution().isBalanced(TreeNode(1)))

    def test_balanced_and_skewed(self) -> None:
        solution = Solution()
        self.assertTrue(solution.isBalanced(TreeNode(1, TreeNode(2))))
        self.assertTrue(solution.isBalanced(TreeNode(3, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7)))))
        self.assertFalse(solution.isBalanced(TreeNode(1, TreeNode(2, TreeNode(3)))))
        self.assertFalse(solution.isBalanced(TreeNode(1, None, TreeNode(2, None, TreeNode(3)))))

    def test_unbalanced_descendant_with_equal_root_heights(self) -> None:
        root = TreeNode(
            1,
            TreeNode(2, TreeNode(3, TreeNode(4))),
            TreeNode(5, TreeNode(6, TreeNode(7)), TreeNode(8)),
        )
        self.assertFalse(Solution().isBalanced(root))


if __name__ == "__main__":
    unittest.main()
