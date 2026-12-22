import unittest

from practice.max_sum_subarray_of_size_k import Solution


class MaxSumSubarrayOfSizeKTests(unittest.TestCase):
    def test_examples(self) -> None:
        solution = Solution()
        self.assertEqual(solution.maxSubarraySum([100, 200, 300, 400], 2), 700)
        self.assertEqual(
            solution.maxSubarraySum([1, 4, 2, 10, 23, 3, 1, 0, 20], 4), 39
        )

    def test_window_boundaries(self) -> None:
        solution = Solution()
        self.assertEqual(solution.maxSubarraySum([7], 1), 7)
        self.assertEqual(solution.maxSubarraySum([1, 4, 2], 1), 4)
        self.assertEqual(solution.maxSubarraySum([1, 4, 2], 3), 7)

    def test_best_window_at_start_or_end(self) -> None:
        solution = Solution()
        self.assertEqual(solution.maxSubarraySum([9, 8, 1, 1], 2), 17)
        self.assertEqual(solution.maxSubarraySum([1, 1, 8, 9], 2), 17)
        self.assertEqual(solution.maxSubarraySum([0, 0, 0], 2), 0)


if __name__ == "__main__":
    unittest.main()
