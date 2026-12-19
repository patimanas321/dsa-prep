import unittest

from practice.subtree_of_another_tree import Solution, TreeNode


class SubtreeOfAnotherTreeTests(unittest.TestCase):
    def test_subtree_matches(self) -> None:
        root = TreeNode(3, TreeNode(4, TreeNode(1), TreeNode(2)), TreeNode(5))
        sub_root = TreeNode(4, TreeNode(1), TreeNode(2))
        self.assertTrue(Solution().isSubtree(root, sub_root))

    def test_rejects_subtree_with_extra_child(self) -> None:
        root = TreeNode(
            3,
            TreeNode(4, TreeNode(1), TreeNode(2, TreeNode(0))),
            TreeNode(5),
        )
        sub_root = TreeNode(4, TreeNode(1), TreeNode(2))
        self.assertFalse(Solution().isSubtree(root, sub_root))

    def test_node_values_must_match_exactly(self) -> None:
        self.assertFalse(
            Solution().isSubtree(TreeNode(12), TreeNode(2))
        )

    def test_empty_subtree(self) -> None:
        self.assertTrue(Solution().isSubtree(TreeNode(1), None))
        self.assertFalse(Solution().isSubtree(None, TreeNode(1)))
        self.assertTrue(Solution().isSubtree(None, None))


if __name__ == "__main__":
    unittest.main()
