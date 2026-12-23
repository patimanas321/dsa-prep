import unittest

from practice.kth_smallest_element_in_a_bst import Solution, TreeNode


class KthSmallestElementInBSTTests(unittest.TestCase):
    def test_examples(self) -> None:
        root = TreeNode(3, TreeNode(1, None, TreeNode(2)), TreeNode(4))
        solution = Solution()
        self.assertEqual(solution.kthSmallest(root, 1), 1)
        self.assertEqual(solution.kthSmallest(root, 2), 2)
        self.assertEqual(solution.kthSmallest(root, 4), 4)

    def test_single_zero_and_negative_values(self) -> None:
        solution = Solution()
        self.assertEqual(solution.kthSmallest(TreeNode(0), 1), 0)
        root = TreeNode(0, TreeNode(-2), TreeNode(3))
        self.assertEqual(solution.kthSmallest(root, 1), -2)
        self.assertEqual(solution.kthSmallest(root, 2), 0)
        self.assertEqual(solution.kthSmallest(root, 3), 3)

    def test_skewed_and_repeated_calls(self) -> None:
        root = TreeNode(1, None, TreeNode(2, None, TreeNode(3)))
        solution = Solution()
        self.assertEqual(solution.kthSmallest(root, 3), 3)
        self.assertEqual(solution.kthSmallest(root, 1), 1)
        self.assertEqual(solution.kthSmallest(root, 2), 2)

    def test_invalid_k(self) -> None:
        with self.assertRaises(ValueError):
            Solution().kthSmallest(TreeNode(1), 2)


if __name__ == "__main__":
    unittest.main()
