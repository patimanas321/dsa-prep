import unittest

from practice.subset_sum import Solution, Solution2D


class SubsetSumTests(unittest.TestCase):
    def test_examples(self) -> None:
        solution = Solution()
        self.assertTrue(solution.isSubsetSum([3, 34, 4, 12, 5, 2], 9))
        self.assertFalse(solution.isSubsetSum([3, 34, 4, 12, 5, 2], 30))

    def test_zero_target_and_empty_input(self) -> None:
        solution = Solution()
        self.assertTrue(solution.isSubsetSum([1, 2, 3], 0))
        self.assertTrue(solution.isSubsetSum([], 0))
        self.assertFalse(solution.isSubsetSum([], 2))

    def test_each_element_can_be_used_only_once(self) -> None:
        solution = Solution()
        self.assertFalse(solution.isSubsetSum([3], 6))
        self.assertTrue(solution.isSubsetSum([3, 3], 6))

    def test_single_element_and_unreachable_target(self) -> None:
        solution = Solution()
        self.assertIs(solution.isSubsetSum([7], 7), True)
        self.assertIs(solution.isSubsetSum([2, 4, 6], 5), False)

    def test_2d_solution(self) -> None:
        solution = Solution2D()
        cases = (
            ([3, 34, 4, 12, 5, 2], 9, True),
            ([3, 34, 4, 12, 5, 2], 30, False),
            ([1, 2, 3], 0, True),
            ([], 0, True),
            ([], 2, False),
            ([3], 6, False),
            ([3, 3], 6, True),
            ([7], 7, True),
            ([2, 4, 6], 5, False),
        )
        for nums, target, expected in cases:
            with self.subTest(nums=nums, target=target):
                self.assertIs(solution.isSubsetSum(nums, target), expected)


if __name__ == "__main__":
    unittest.main()
