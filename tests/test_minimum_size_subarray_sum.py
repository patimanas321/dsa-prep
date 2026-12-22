import unittest

from practice.minimum_size_subarray_sum import Solution


class MinimumSizeSubarraySumTests(unittest.TestCase):
    def test_examples(self) -> None:
        solution = Solution()
        self.assertEqual(solution.minSubArrayLen(7, [2, 3, 1, 2, 4, 3]), 2)
        self.assertEqual(solution.minSubArrayLen(4, [1, 4, 4]), 1)
        self.assertEqual(solution.minSubArrayLen(11, [1, 1, 1, 1, 1, 1, 1, 1]), 0)

    def test_single_element_and_full_array(self) -> None:
        solution = Solution()
        self.assertEqual(solution.minSubArrayLen(5, [5]), 1)
        self.assertEqual(solution.minSubArrayLen(5, [8]), 1)
        self.assertEqual(solution.minSubArrayLen(6, [5]), 0)
        self.assertEqual(solution.minSubArrayLen(6, [1, 2, 3]), 3)

    def test_shrinking_and_window_positions(self) -> None:
        solution = Solution()
        self.assertEqual(solution.minSubArrayLen(7, [2, 5, 1, 1, 1]), 2)
        self.assertEqual(solution.minSubArrayLen(7, [1, 1, 1, 2, 5]), 2)
        self.assertEqual(solution.minSubArrayLen(8, [1, 2, 3, 4, 5]), 2)
        self.assertEqual(solution.minSubArrayLen(3, [2, 3, 1, 1]), 1)


if __name__ == "__main__":
    unittest.main()
