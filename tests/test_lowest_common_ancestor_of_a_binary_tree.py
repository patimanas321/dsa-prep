import unittest

from practice.lowest_common_ancestor_of_a_binary_tree import Solution, TreeNode


class LowestCommonAncestorTests(unittest.TestCase):
    def test_nodes_in_different_subtrees(self) -> None:
        node_5 = TreeNode(5, TreeNode(6), TreeNode(2, TreeNode(7), TreeNode(4)))
        node_1 = TreeNode(1, TreeNode(0), TreeNode(8))
        root = TreeNode(3, node_5, node_1)

        self.assertIs(Solution().lowestCommonAncestor(root, node_5, node_1), root)

    def test_one_node_is_ancestor_of_the_other(self) -> None:
        node_4 = TreeNode(4)
        node_5 = TreeNode(5, TreeNode(6), TreeNode(2, TreeNode(7), node_4))
        root = TreeNode(3, node_5, TreeNode(1, TreeNode(0), TreeNode(8)))

        self.assertIs(Solution().lowestCommonAncestor(root, node_5, node_4), node_5)


if __name__ == "__main__":
    unittest.main()
