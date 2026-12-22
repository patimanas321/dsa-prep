import unittest

from practice.find_first_and_last_position import Solution


class FindFirstAndLastPositionTests(unittest.TestCase):
    def test_examples(self) -> None:
        solution = Solution()
        self.assertEqual(solution.searchRange([5, 7, 7, 8, 8, 10], 8), [3, 4])
        self.assertEqual(solution.searchRange([5, 7, 7, 8, 8, 10], 6), [-1, -1])
        self.assertEqual(solution.searchRange([], 0), [-1, -1])

    def test_single_and_all_equal(self) -> None:
        solution = Solution()
        self.assertEqual(solution.searchRange([2], 2), [0, 0])
        self.assertEqual(solution.searchRange([2], 3), [-1, -1])
        self.assertEqual(solution.searchRange([4, 4, 4, 4], 4), [0, 3])
        self.assertEqual(solution.searchRange([4, 4, 4, 4], 3), [-1, -1])

    def test_runs_at_both_ends_and_middle(self) -> None:
        solution = Solution()
        nums = [-3, -3, 0, 2, 2, 2, 5, 9, 9]
        self.assertEqual(solution.searchRange(nums, -3), [0, 1])
        self.assertEqual(solution.searchRange(nums, 2), [3, 5])
        self.assertEqual(solution.searchRange(nums, 9), [7, 8])
        self.assertEqual(solution.searchRange(nums, 5), [6, 6])

    def test_absent_targets(self) -> None:
        solution = Solution()
        nums = [-5, -2, -2, 1, 4]
        self.assertEqual(solution.searchRange(nums, -6), [-1, -1])
        self.assertEqual(solution.searchRange(nums, 0), [-1, -1])
        self.assertEqual(solution.searchRange(nums, 5), [-1, -1])


if __name__ == "__main__":
    unittest.main()
