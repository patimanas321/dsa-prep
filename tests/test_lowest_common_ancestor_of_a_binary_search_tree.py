import unittest

from practice.lowest_common_ancestor_of_a_binary_search_tree import Solution, TreeNode


class LowestCommonAncestorBSTTests(unittest.TestCase):
    def setUp(self) -> None:
        self.node0 = TreeNode(0)
        self.node3 = TreeNode(3)
        self.node5 = TreeNode(5)
        self.node4 = TreeNode(4, self.node3, self.node5)
        self.node2 = TreeNode(2, self.node0, self.node4)
        self.node7 = TreeNode(7)
        self.node9 = TreeNode(9)
        self.node8 = TreeNode(8, self.node7, self.node9)
        self.root = TreeNode(6, self.node2, self.node8)
        self.solution = Solution()

    def test_nodes_in_different_subtrees(self) -> None:
        self.assertIs(self.solution.lowestCommonAncestor(self.root, self.node2, self.node8), self.root)
        self.assertIs(self.solution.lowestCommonAncestor(self.root, self.node8, self.node2), self.root)

    def test_nodes_in_same_subtree(self) -> None:
        self.assertIs(self.solution.lowestCommonAncestor(self.root, self.node3, self.node5), self.node4)
        self.assertIs(self.solution.lowestCommonAncestor(self.root, self.node7, self.node9), self.node8)

    def test_target_is_ancestor(self) -> None:
        self.assertIs(self.solution.lowestCommonAncestor(self.root, self.node2, self.node4), self.node2)
        self.assertIs(self.solution.lowestCommonAncestor(self.root, self.node7, self.root), self.root)

    def test_skewed_tree(self) -> None:
        last = TreeNode(3)
        middle = TreeNode(2, None, last)
        root = TreeNode(1, None, middle)
        self.assertIs(self.solution.lowestCommonAncestor(root, middle, last), middle)


if __name__ == "__main__":
    unittest.main()
