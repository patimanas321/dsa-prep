# Problem: https://leetcode.com/problems/coin-change/
from functools import lru_cache
from math import inf


class Solution:
    # Recursive version
    # def coinChange(self, coins: list[int], amount: int) -> int:
    #     n = len(coins)

    #     @lru_cache(maxsize=None)
    #     def recurse(i: int, remaining: int) -> float:
    #         if remaining == 0:
    #             return 0
    #         if remaining < 0 or i == n:
    #             return inf

    #         skip_coin = recurse(i + 1, remaining)
    #         use_coin = 1 + recurse(i, remaining - coins[i])
    #         return min(skip_coin, use_coin)

    #     result = recurse(0, amount)
    #     return -1 if result == inf else int(result)

    # Bottom-up DP with one dimension
    def coinChange(self, coins: list[int], amount: int) -> int:
        # dp[amt] is the fewest coins needed; infinity means not yet reachable.
        dp = [inf] * (amount + 1)
        dp[0] = 0

        for amt in range(1, amount + 1):
            for coin in coins:
                if coin <= amt:
                    # Add this coin to the best solution for the remaining amount.
                    # Reusing a coin is allowed, so it remains available at every amount.
                    dp[amt] = min(
                        dp[amt],
                        dp[amt - coin] + 1,
                    )

        return -1 if dp[amount] == inf else int(dp[amount])

    # Bottom-up DP with coin types and amounts
    def coinChange2D(self, coins: list[int], amount: int) -> int:
        n = len(coins)
        dp = [[inf] * (amount + 1) for _ in range(n + 1)]
        for i in range(n + 1):
            dp[i][0] = 0

        for i in range(1, n + 1):
            coin = coins[i - 1]
            for amt in range(1, amount + 1):
                skip = dp[i - 1][amt]
                take = inf
                if coin <= amt:
                    # Stay in this row because the coin can be used again.
                    take = 1 + dp[i][amt - coin]
                dp[i][amt] = min(skip, take)

        return -1 if dp[n][amount] == inf else int(dp[n][amount])


if __name__ == "__main__":
    # Expected output:
    # coins=[1, 2, 5], amount=11: 3
    # coins=[2], amount=3: -1
    # coins=[1], amount=0: 0
    examples = (
        ([1, 2, 5], 11),
        ([2], 3),
        ([1], 0),
    )
    for coins, amount in examples:
        result = Solution().coinChange(coins, amount)
        print(f"coins={coins}, amount={amount}: {result}")
