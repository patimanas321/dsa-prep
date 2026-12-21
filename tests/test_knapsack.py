import unittest

from practice.knapsack import Solution, Solution2D


class KnapsackTests(unittest.TestCase):
    def test_examples(self) -> None:
        solution = Solution()
        self.assertEqual(solution.knapsack(4, [1, 2, 3], [4, 5, 1]), 3)
        self.assertEqual(solution.knapsack(3, [1, 2, 3], [4, 5, 6]), 0)
        self.assertEqual(solution.knapsack(5, [10, 40, 30, 50], [5, 4, 2, 3]), 80)

    def test_empty_or_zero_capacity(self) -> None:
        solution = Solution()
        self.assertEqual(solution.knapsack(0, [10], [2]), 0)
        self.assertEqual(solution.knapsack(5, [], []), 0)

    def test_each_item_can_be_used_only_once(self) -> None:
        self.assertEqual(Solution().knapsack(4, [6], [2]), 6)

    def test_selects_best_combination(self) -> None:
        self.assertEqual(Solution().knapsack(7, [16, 19, 23], [2, 3, 4]), 42)

    def test_2d_solution(self) -> None:
        solution = Solution2D()
        cases = (
            (4, [1, 2, 3], [4, 5, 1], 3),
            (3, [1, 2, 3], [4, 5, 6], 0),
            (5, [10, 40, 30, 50], [5, 4, 2, 3], 80),
            (0, [10], [2], 0),
            (5, [], [], 0),
            (4, [6], [2], 6),
            (7, [16, 19, 23], [2, 3, 4], 42),
        )
        for capacity, values, weights, expected in cases:
            with self.subTest(capacity=capacity, values=values, weights=weights):
                self.assertEqual(solution.knapsack(capacity, values, weights), expected)


if __name__ == "__main__":
    unittest.main()
