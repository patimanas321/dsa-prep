import unittest

from practice.longest_increasing_subsequence import Solution, SolutionOptimal, SolutionRecursive


class LongestIncreasingSubsequenceTests(unittest.TestCase):
    def assert_lis(self, nums: list[int], expected: int) -> None:
        solution = Solution()
        self.assertEqual(SolutionRecursive().lengthOfLISRecursive(nums), expected)
        self.assertEqual(solution.lengthOfLIS(nums), expected)
        self.assertEqual(SolutionOptimal().lengthOfLIS(nums), expected)

    def test_subsequence_can_skip_elements(self) -> None:
        self.assert_lis([1, 3, 2, 4], 3)

    def test_longest_subsequence_can_start_later(self) -> None:
        self.assert_lis([5, 1, 2, 3], 3)

    def test_single_empty_and_duplicate_values(self) -> None:
        self.assert_lis([7], 1)
        self.assert_lis([], 0)
        self.assert_lis([7, 7, 7], 1)

    def test_tail_replacement_enables_longer_subsequence(self) -> None:
        self.assert_lis([3, 5, 6, 2, 3, 4, 5], 4)


if __name__ == "__main__":
    unittest.main()
