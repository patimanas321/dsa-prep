# Problem: https://leetcode.com/problems/coin-change-ii/
class Solution:
    # Bottom-up DP with one dimension
    def change(self, amount: int, coins: list[int]) -> int:
        dp = [0] * (amount + 1)
        dp[0] = 1

        for coin in coins:
            # Process each coin once, counting combinations rather than orders.
            for amt in range(coin, amount + 1):
                dp[amt] += dp[amt - coin]

        return dp[amount]

    # Bottom-up DP with coin types and amounts
    def change2D(self, amount: int, coins: list[int]) -> int:
        n = len(coins)
        dp = [[0] * (amount + 1) for _ in range(n + 1)]
        for i in range(n + 1):
            dp[i][0] = 1

        for i in range(1, n + 1):
            coin = coins[i - 1]
            for amt in range(1, amount + 1):
                skip = dp[i - 1][amt]
                take = 0
                if coin <= amt:
                    # Stay in this row because the coin can be used again.
                    take = dp[i][amt - coin]
                dp[i][amt] = skip + take

        return dp[n][amount]


if __name__ == "__main__":
    examples = (
        (5, [1, 2, 5], 4),
        (3, [2], 0),
        (10, [10], 1),
    )
    for amount, coins, expected in examples:
        actual = Solution().change(amount, coins)
        print(f"amount={amount}, coins={coins}: expected={expected}, actual={actual}")
