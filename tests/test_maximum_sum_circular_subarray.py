import unittest

from practice.maximum_sum_circular_subarray import Solution


class MaximumSumCircularSubarrayTests(unittest.TestCase):
    def test_examples(self) -> None:
        solution = Solution()
        self.assertEqual(solution.maxSubarraySumCircular([1, -2, 3, -2]), 3)
        self.assertEqual(solution.maxSubarraySumCircular([5, -3, 5]), 10)
        self.assertEqual(solution.maxSubarraySumCircular([-3, -2, -3]), -2)

    def test_single_values_and_all_negative(self) -> None:
        solution = Solution()
        self.assertEqual(solution.maxSubarraySumCircular([7]), 7)
        self.assertEqual(solution.maxSubarraySumCircular([-7]), -7)
        self.assertEqual(solution.maxSubarraySumCircular([-5, -1, -4]), -1)

    def test_zero_and_full_array(self) -> None:
        solution = Solution()
        self.assertEqual(solution.maxSubarraySumCircular([0, 0]), 0)
        self.assertEqual(solution.maxSubarraySumCircular([-2, 0, -3]), 0)
        self.assertEqual(solution.maxSubarraySumCircular([1, 2, 3]), 6)

    def test_wrap_and_no_reuse_of_elements(self) -> None:
        solution = Solution()
        self.assertEqual(solution.maxSubarraySumCircular([8, -1, -3, 8]), 16)
        self.assertEqual(solution.maxSubarraySumCircular([3, -1, 2, -1]), 4)


if __name__ == "__main__":
    unittest.main()
