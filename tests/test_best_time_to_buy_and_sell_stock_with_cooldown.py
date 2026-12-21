import unittest

from practice.best_time_to_buy_and_sell_stock_with_cooldown import (
    Solution,
    SolutionOptimal,
    SolutionRecursive,
)


class StockWithCooldownTests(unittest.TestCase):
    def assert_profit(self, prices: list[int], expected: int) -> None:
        solution = Solution()
        self.assertEqual(SolutionRecursive().maxProfitRecursive(prices), expected)
        self.assertEqual(SolutionRecursive().maxProfitRecursiveMemoized(prices), expected)
        self.assertEqual(solution.maxProfit(prices), expected)
        self.assertEqual(SolutionOptimal().maxProfit(prices), expected)

    def test_examples(self) -> None:
        self.assert_profit([1, 2, 3, 0, 2], 3)
        self.assert_profit([1], 0)

    def test_no_profitable_trade(self) -> None:
        self.assert_profit([], 0)
        self.assert_profit([5, 4, 3, 2], 0)
        self.assert_profit([0, 0, 0], 0)

    def test_one_transaction(self) -> None:
        self.assert_profit([1, 2], 1)
        self.assert_profit([1, 2, 3], 2)
        self.assert_profit([1, 1, 5], 4)

    def test_multiple_transactions_with_cooldown(self) -> None:
        self.assert_profit([6, 1, 6, 4, 3, 0, 2], 7)

    def test_dp_handles_maximum_length(self) -> None:
        self.assertEqual(Solution().maxProfit([1] * 5000), 0)
        self.assertEqual(SolutionOptimal().maxProfit([1] * 5000), 0)

    def test_memoized_handles_repeated_states(self) -> None:
        self.assertEqual(SolutionRecursive().maxProfitRecursiveMemoized([1] * 100), 0)


if __name__ == "__main__":
    unittest.main()
