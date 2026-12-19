import unittest

from practice.coin_change import Solution


class CoinChangeTests(unittest.TestCase):
    def test_examples(self) -> None:
        solution = Solution()
        self.assertEqual(solution.coinChange([1, 2, 5], 11), 3)
        self.assertEqual(solution.coinChange([2], 3), -1)
        self.assertEqual(solution.coinChange([1], 0), 0)

    def test_handles_maximum_amount_without_recursion(self) -> None:
        self.assertEqual(Solution().coinChange([1], 10_000), 10_000)


if __name__ == "__main__":
    unittest.main()
