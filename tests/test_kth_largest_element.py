import unittest

from practice.kth_largest_element import Solution


class KthLargestElementTests(unittest.TestCase):
    def test_examples(self) -> None:
        solution = Solution()
        self.assertEqual(solution.findKthLargest([3, 2, 1, 5, 6, 4], 2), 5)
        self.assertEqual(
            solution.findKthLargest([3, 2, 3, 1, 2, 4, 5, 5, 6], 4), 4
        )

    def test_duplicates(self) -> None:
        self.assertEqual(Solution().findKthLargest([5, 5, 5, 1], 3), 5)

    def test_boundary_k_values(self) -> None:
        nums = [1, 9, 3]
        solution = Solution()
        self.assertEqual(solution.findKthLargest(nums.copy(), 1), 9)
        self.assertEqual(solution.findKthLargest(nums.copy(), len(nums)), 1)

    def test_negative_values(self) -> None:
        self.assertEqual(Solution().findKthLargest([-5, -1, -3], 2), -3)


if __name__ == "__main__":
    unittest.main()
