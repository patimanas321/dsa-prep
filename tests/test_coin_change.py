import unittest

from practice.coin_change import Solution, Solution2D, SolutionRecursive


class CoinChangeTests(unittest.TestCase):
    def test_examples(self) -> None:
        solution = Solution()
        self.assertEqual(solution.coinChange([1, 2, 5], 11), 3)
        self.assertEqual(solution.coinChange([2], 3), -1)
        self.assertEqual(solution.coinChange([1], 0), 0)

    def test_handles_maximum_amount_without_recursion(self) -> None:
        self.assertEqual(Solution().coinChange([1], 10_000), 10_000)

    def test_2d_solution(self) -> None:
        solution = Solution2D()
        cases = (
            ([1, 2, 5], 11, 3),
            ([2], 3, -1),
            ([1], 0, 0),
            ([2], 6, 3),
            ([2, 5], 1, -1),
        )
        for coins, amount, expected in cases:
            with self.subTest(coins=coins, amount=amount):
                self.assertEqual(solution.coinChange(coins, amount), expected)

    def test_recursive_solution(self) -> None:
        solution = SolutionRecursive()
        cases = (
            ([1, 2, 5], 11, 3),
            ([2], 3, -1),
            ([1], 0, 0),
            ([2], 6, 3),
            ([], 1, -1),
        )
        for coins, amount, expected in cases:
            with self.subTest(coins=coins, amount=amount):
                self.assertEqual(solution.coinChange(coins, amount), expected)


if __name__ == "__main__":
    unittest.main()
