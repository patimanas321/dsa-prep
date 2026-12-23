from __future__ import annotations

import unittest

from practice.delete_node_in_a_bst import Solution, TreeNode


def tree_shape(root: TreeNode | None) -> tuple | None:
    if root is None:
        return None
    return root.val, tree_shape(root.left), tree_shape(root.right)


class DeleteNodeInBSTTests(unittest.TestCase):
    def test_deletes_node_with_two_children_using_successor(self) -> None:
        root = TreeNode(
            5,
            TreeNode(3),
            TreeNode(8, TreeNode(6, None, TreeNode(7)), TreeNode(9)),
        )

        result = Solution().deleteNode(root, 5)

        self.assertIs(result, root)
        self.assertEqual(
            tree_shape(result),
            (6, (3, None, None), (8, (7, None, None), (9, None, None))),
        )

    def test_deletes_leaf_and_node_with_one_child(self) -> None:
        root = TreeNode(5, TreeNode(3, TreeNode(2)), TreeNode(8))
        solution = Solution()

        root = solution.deleteNode(root, 3)
        self.assertEqual(tree_shape(root), (5, (2, None, None), (8, None, None)))

        root = solution.deleteNode(root, 2)
        self.assertEqual(tree_shape(root), (5, None, (8, None, None)))

    def test_missing_key_and_empty_tree(self) -> None:
        root = TreeNode(2, TreeNode(1), TreeNode(3))

        self.assertIs(Solution().deleteNode(root, 4), root)
        self.assertEqual(tree_shape(root), (2, (1, None, None), (3, None, None)))
        self.assertIsNone(Solution().deleteNode(None, 1))

    def test_deleting_root_with_one_child(self) -> None:
        child = TreeNode(2)
        root = TreeNode(1, None, child)

        self.assertIs(Solution().deleteNode(root, 1), child)


if __name__ == "__main__":
    unittest.main()
