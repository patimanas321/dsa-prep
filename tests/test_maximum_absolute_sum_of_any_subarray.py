import unittest

from practice.maximum_absolute_sum_of_any_subarray import Solution


class MaximumAbsoluteSumTests(unittest.TestCase):
    def test_examples(self) -> None:
        solution = Solution()
        self.assertEqual(solution.maxAbsoluteSum([1, -3, 2, 3, -4]), 5)
        self.assertEqual(solution.maxAbsoluteSum([2, -5, 1, -4, 3, -2]), 8)

    def test_single_values_and_zeros(self) -> None:
        solution = Solution()
        self.assertEqual(solution.maxAbsoluteSum([0]), 0)
        self.assertEqual(solution.maxAbsoluteSum([-7]), 7)
        self.assertEqual(solution.maxAbsoluteSum([0, 0, 0]), 0)

    def test_positive_and_negative_subarrays(self) -> None:
        solution = Solution()
        self.assertEqual(solution.maxAbsoluteSum([1, 2, 3]), 6)
        self.assertEqual(solution.maxAbsoluteSum([-1, -2, -3]), 6)
        self.assertEqual(solution.maxAbsoluteSum([4, -10, 3]), 10)
        self.assertEqual(solution.maxAbsoluteSum([-3, 5, -1, 4, -2]), 8)


if __name__ == "__main__":
    unittest.main()
