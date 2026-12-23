import unittest

from practice.same_tree import Solution, TreeNode


class SameTreeTests(unittest.TestCase):
    def test_empty_and_single_nodes(self) -> None:
        solution = Solution()
        self.assertTrue(solution.isSameTree(None, None))
        self.assertFalse(solution.isSameTree(TreeNode(1), None))
        self.assertFalse(solution.isSameTree(None, TreeNode(1)))
        self.assertTrue(solution.isSameTree(TreeNode(1), TreeNode(1)))
        self.assertFalse(solution.isSameTree(TreeNode(1), TreeNode(2)))

    def test_same_values_and_structure(self) -> None:
        p = TreeNode(1, TreeNode(2, TreeNode(4)), TreeNode(3))
        q = TreeNode(1, TreeNode(2, TreeNode(4)), TreeNode(3))
        self.assertTrue(Solution().isSameTree(p, q))

    def test_different_structure_or_nested_value(self) -> None:
        solution = Solution()
        self.assertFalse(solution.isSameTree(TreeNode(1, TreeNode(2)), TreeNode(1, None, TreeNode(2))))
        self.assertFalse(
            solution.isSameTree(
                TreeNode(1, TreeNode(2), TreeNode(3)),
                TreeNode(1, TreeNode(2), TreeNode(4)),
            )
        )


if __name__ == "__main__":
    unittest.main()
