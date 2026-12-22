import unittest

from practice.maximum_subarray_sum_with_one_deletion import Solution


class MaximumSubarraySumWithOneDeletionTests(unittest.TestCase):
    def test_examples(self) -> None:
        solution = Solution()
        self.assertEqual(solution.maximumSum([1, -2, 0, 3]), 4)
        self.assertEqual(solution.maximumSum([1, -2, -2, 3]), 3)
        self.assertEqual(solution.maximumSum([-1, -1, -1, -1]), -1)

    def test_nonempty_result(self) -> None:
        solution = Solution()
        self.assertEqual(solution.maximumSum([-5]), -5)
        self.assertEqual(solution.maximumSum([0]), 0)
        self.assertEqual(solution.maximumSum([-5, -2, -3]), -2)

    def test_optional_deletion(self) -> None:
        solution = Solution()
        self.assertEqual(solution.maximumSum([1, 2, 3]), 6)
        self.assertEqual(solution.maximumSum([1, -5, 2, 3]), 6)
        self.assertEqual(solution.maximumSum([2, -1, 2, -1, 2]), 5)
        self.assertEqual(solution.maximumSum([0, -2, 0]), 0)


if __name__ == "__main__":
    unittest.main()
