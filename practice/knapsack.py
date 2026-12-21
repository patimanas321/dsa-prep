# Problem: https://www.geeksforgeeks.org/problems/0-1-knapsack-problem0945/1
class Solution:
    def knapsack(self, W: int, val: list[int], wt: list[int]) -> int:
        n = len(wt)
        dp = [[0] * (W + 1) for _ in range(n + 1)]

        for i in range(1, n + 1):
            weight = wt[i -1]
            value = val[i -1]
            for w in range(1, W + 1):
                skip = dp[i-1][w]
                take = 0
                if weight <= w:
                    take = value + dp[i -1][w-weight]
                
                dp[i][w] = max(take, skip)
        
        return dp[n][W]

    def knapsack1D(self, W: int, val: list[int], wt: list[int]) -> int:
        dp = [0] * (W + 1)

        for i in range(len(wt)):
            weight = wt[i]
            value = val[i]
            # Go backwards so this item cannot be used more than once.
            for w in range(W, weight - 1, -1):
                skip = dp[w]
                take = value + dp[w - weight]
                dp[w] = max(take, skip)

        return dp[W]


if __name__ == "__main__":
    examples = (
        (4, [1, 2, 3], [4, 5, 1], 3),
        (3, [1, 2, 3], [4, 5, 6], 0),
        (5, [10, 40, 30, 50], [5, 4, 2, 3], 80),
    )
    for W, val, wt, expected in examples:
        actual = Solution().knapsack(W, val, wt)
        print(f"W={W}, val={val}, wt={wt}: expected={expected}, actual={actual}")
