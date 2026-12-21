import unittest

from practice.target_sum import Solution, Solution2D


class TargetSumTests(unittest.TestCase):
    def test_examples(self) -> None:
        solution = Solution()
        self.assertEqual(solution.findTargetSumWays([1, 1, 1, 1, 1], 3), 5)
        self.assertEqual(solution.findTargetSumWays([1], 1), 1)

    def test_negative_and_zero_targets(self) -> None:
        solution = Solution()
        self.assertEqual(solution.findTargetSumWays([1, 1, 1, 1, 1], -3), 5)
        self.assertEqual(solution.findTargetSumWays([1], -1), 1)
        self.assertEqual(solution.findTargetSumWays([1, 2, 3], 0), 2)

    def test_unreachable_targets(self) -> None:
        solution = Solution()
        self.assertEqual(solution.findTargetSumWays([1], 2), 0)
        self.assertEqual(solution.findTargetSumWays([1], -2), 0)
        self.assertEqual(solution.findTargetSumWays([1, 2, 3], 1), 0)
        self.assertEqual(solution.findTargetSumWays([2, 3, 7], 0), 0)

    def test_zero_values(self) -> None:
        solution = Solution()
        self.assertEqual(solution.findTargetSumWays([0], 0), 2)
        self.assertEqual(solution.findTargetSumWays([0, 0, 1], 1), 4)
        self.assertEqual(solution.findTargetSumWays([0] * 20, 0), 1_048_576)

    def test_2d_solution(self) -> None:
        solution = Solution2D()
        cases = (
            ([1, 1, 1, 1, 1], 3, 5),
            ([1], 1, 1),
            ([1, 1, 1, 1, 1], -3, 5),
            ([1], -1, 1),
            ([1, 2, 3], 0, 2),
            ([1], 2, 0),
            ([1], -2, 0),
            ([1, 2, 3], 1, 0),
            ([2, 3, 7], 0, 0),
            ([0], 0, 2),
            ([0, 0, 1], 1, 4),
            ([0] * 20, 0, 1_048_576),
        )
        for nums, target, expected in cases:
            with self.subTest(nums=nums, target=target):
                self.assertEqual(solution.findTargetSumWays(nums, target), expected)


if __name__ == "__main__":
    unittest.main()
