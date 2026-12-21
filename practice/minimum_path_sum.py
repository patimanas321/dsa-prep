# Problem: https://leetcode.com/problems/minimum-path-sum/
from math import inf


class Solution:
    def minPathSum(self, grid: list[list[int]]) -> int:
        rows = len(grid)
        cols = len(grid[0])

        dp = [[inf] * (cols + 1) for _ in range(rows + 1)]
        dp[0][1] = 0

        for i in range(1, rows + 1):
            for j in range(1, cols + 1):
                dp[i][j] = grid[i-1][j-1] + min(dp[i - 1][j], dp[i][j - 1])

        return dp[rows][cols]

if __name__ == "__main__":
    examples = (
        ([[1, 3, 1], [1, 5, 1], [4, 2, 1]], 7),
        ([[1, 2, 3], [4, 5, 6]], 12),
        ([[5]], 5),
    )
    for grid, expected in examples:
        actual = Solution().minPathSum(grid)
        print(f"grid={grid}: expected={expected}, actual={actual}")
