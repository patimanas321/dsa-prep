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

    # Bottom-up DP
    def coinChange(self, coins: list[int], amount: int) -> int:
        dp = [inf] * (amount + 1)
        dp[0] = 0

        for amt in range(1, amount + 1):
            for coin in coins:
                if coin <= amt:
                    dp[amt] = min(
                        dp[amt],
                        dp[amt - coin] + 1,
                    )

        return -1 if dp[amount] == inf else int(dp[amount])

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
