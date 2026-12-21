# Problem: https://leetcode.com/problems/best-time-to-buy-and-sell-stock-with-cooldown/
from functools import lru_cache


class Solution:
    # Bottom-up DP: O(n) time and O(n) space.
    def maxProfit(self, prices: list[int]) -> int:
        n = len(prices)
        dp_ready = [0] * (n + 2)
        dp_holding = [0] * (n + 2)

        for i in range(n - 1, -1, -1):
            wait = dp_ready[i + 1]
            buy = -prices[i] + dp_holding[i + 1]
            dp_ready[i] = max(wait, buy)

            wait = dp_holding[i + 1]
            sell = prices[i] + dp_ready[i + 2]
            dp_holding[i] = max(wait, sell)

        return dp_ready[0]


class SolutionOptimal:
    # Keep the states needed for the next two days. Time: O(n), space: O(1).
    def maxProfit(self, prices: list[int]) -> int:
        ready_next = 0
        ready_after_next = 0
        holding_next = 0

        for i in range(len(prices) - 1, -1, -1):
            wait = ready_next
            buy = -prices[i] + holding_next
            ready = max(wait, buy)

            wait = holding_next
            sell = prices[i] + ready_after_next
            holding = max(wait, sell)

            ready_after_next = ready_next
            ready_next = ready
            holding_next = holding

        return ready_next


class SolutionRecursive:
    # Recursive: O(2^n) time and O(n) call-stack space.
    def maxProfitRecursive(self, prices: list[int]) -> int:
        def recurse(i: int, holding: bool) -> int:
            if i >= len(prices):
                return 0

            #  We can always wait - first option
            wait = recurse(i + 1, holding)

            # If you are holding a stock - either you can sell or wait
            if holding:
                # After sel, thhre must be a cooldown. Hence recurse(i + 2, False)
                sell = prices[i] + recurse(i + 2, False)
                return max (wait, sell)
            else:
                buy = -prices[i] + recurse(i + 1, True)
                return max(wait, buy)

        return recurse(0, False)

    # Recursive DP with memoization: O(n) time and O(n) space.
    def maxProfitRecursiveMemoized(self, prices: list[int]) -> int:
        @lru_cache(maxsize=None)
        def recurse(i: int, holding: bool) -> int:
            if i >= len(prices):
                return 0

            wait = recurse(i + 1, holding)

            if holding:
                sell = prices[i] + recurse(i + 2, False)
                return max(wait, sell)
            else:
                buy = -prices[i] + recurse(i + 1, True)
                return max(wait, buy)

        return recurse(0, False)


if __name__ == "__main__":
    examples = (
        ([1, 2, 3, 0, 2], 3),
        ([1], 0),
        ([6, 1, 6, 4, 3, 0, 2], 7),
    )
    for prices, expected in examples:
        actual = Solution().maxProfit(prices)
        print(f"prices={prices}: expected={expected}, actual={actual}")
