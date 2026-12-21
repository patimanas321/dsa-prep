import unittest

from practice.coin_change_ii import Solution, Solution2D


class CoinChangeIITests(unittest.TestCase):
    def test_examples(self) -> None:
        solution = Solution()
        self.assertEqual(solution.change(5, [1, 2, 5]), 4)
        self.assertEqual(solution.change(3, [2]), 0)
        self.assertEqual(solution.change(10, [10]), 1)

    def test_zero_amount(self) -> None:
        self.assertEqual(Solution().change(0, [2, 5]), 1)

    def test_coins_can_be_reused(self) -> None:
        solution = Solution()
        self.assertEqual(solution.change(6, [2]), 1)
        self.assertEqual(solution.change(7, [2]), 0)

    def test_counts_combinations_not_orders(self) -> None:
        solution = Solution()
        self.assertEqual(solution.change(3, [1, 2]), 2)
        self.assertEqual(solution.change(10, [2, 3, 5]), 4)

    def test_2d_solution(self) -> None:
        solution = Solution2D()
        cases = (
            (5, [1, 2, 5], 4),
            (3, [2], 0),
            (10, [10], 1),
            (0, [2, 5], 1),
            (6, [2], 1),
            (7, [2], 0),
            (3, [1, 2], 2),
            (10, [2, 3, 5], 4),
        )
        for amount, coins, expected in cases:
            with self.subTest(amount=amount, coins=coins):
                self.assertEqual(solution.change(amount, coins), expected)


if __name__ == "__main__":
    unittest.main()
