import unittest

from practice.validate_binary_search_tree import Solution, TreeNode


class ValidateBinarySearchTreeTests(unittest.TestCase):
    def test_valid_bst(self) -> None:
        root = TreeNode(2, TreeNode(1), TreeNode(3))
        self.assertTrue(Solution().isValidBST(root))

    def test_rejects_value_outside_ancestor_bounds(self) -> None:
        root = TreeNode(5, TreeNode(1, None, TreeNode(6)), TreeNode(7))
        self.assertFalse(Solution().isValidBST(root))

    def test_rejects_duplicate_values(self) -> None:
        self.assertFalse(
            Solution().isValidBST(TreeNode(2, TreeNode(2), TreeNode(3)))
        )
        self.assertFalse(
            Solution().isValidBST(TreeNode(2, TreeNode(1), TreeNode(2)))
        )

    def test_empty_tree_is_valid(self) -> None:
        self.assertTrue(Solution().isValidBST(None))


if __name__ == "__main__":
    unittest.main()
