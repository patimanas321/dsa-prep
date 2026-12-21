import unittest

from practice.min_cost_climbing_stairs import Solution, SolutionOptimal


class MinCostClimbingStairsTests(unittest.TestCase):
    def assert_min_cost(self, cost: list[int], expected: int) -> None:
        solution = Solution()
        self.assertEqual(solution.minCostClimbingStairs(cost), expected)
        self.assertEqual(SolutionOptimal().minCostClimbingStairs(cost), expected)

    def test_examples(self) -> None:
        self.assert_min_cost([10, 15, 20], 15)
        self.assert_min_cost(
            [1, 100, 1, 1, 1, 100, 1, 1, 100, 1],
            6,
        )

    def test_two_steps(self) -> None:
        self.assert_min_cost([1, 10], 1)
        self.assert_min_cost([10, 1], 1)
        self.assert_min_cost([0, 0], 0)

    def test_maximum_length(self) -> None:
        self.assert_min_cost([1] * 1000, 500)


if __name__ == "__main__":
    unittest.main()
