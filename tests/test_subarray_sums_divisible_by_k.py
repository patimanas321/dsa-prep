import unittest

from practice.subarray_sums_divisible_by_k import Solution


class SubarraySumsDivisibleByKTests(unittest.TestCase):
    def test_examples(self) -> None:
        solution = Solution()
        self.assertEqual(solution.subarraysDivByK([4, 5, 0, -2, -3, 1], 5), 7)
        self.assertEqual(solution.subarraysDivByK([5], 9), 0)

    def test_single_values_and_zeros(self) -> None:
        solution = Solution()
        self.assertEqual(solution.subarraysDivByK([0], 5), 1)
        self.assertEqual(solution.subarraysDivByK([-10], 5), 1)
        self.assertEqual(solution.subarraysDivByK([0, 0, 0, 0], 5), 10)

    def test_overlapping_subarrays(self) -> None:
        solution = Solution()
        self.assertEqual(solution.subarraysDivByK([5, 5, 5], 5), 6)
        self.assertEqual(solution.subarraysDivByK([1, 2, 3], 3), 3)

    def test_negative_values_and_large_k(self) -> None:
        solution = Solution()
        self.assertEqual(solution.subarraysDivByK([-1, 2, 9], 2), 2)
        self.assertEqual(solution.subarraysDivByK([-2, 2, -2], 3), 2)
        self.assertEqual(solution.subarraysDivByK([-1, 1], 10_000), 1)


if __name__ == "__main__":
    unittest.main()
