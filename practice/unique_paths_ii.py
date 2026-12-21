# Problem: https://leetcode.com/problems/unique-paths-ii/
class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: list[list[int]]) -> int:
        rows = len(obstacleGrid)
        cols = len(obstacleGrid[0])

        dp = [[0] * (cols + 1) for _ in range(rows + 1)]
        # Seed above the start so dp[1][1] gets one path; dp[1][0] also works.
        dp[0][1] = 1

        for i in range(1, rows + 1):
            for j in range(1, cols + 1):
                if obstacleGrid[i - 1][j - 1] == 0:
                    dp[i][j] = dp[i - 1][j] + dp[i][j - 1]

        return dp[rows][cols]


if __name__ == "__main__":
    examples = (
        ([[0, 0, 0], [0, 1, 0], [0, 0, 0]], 2),
        ([[0, 1], [0, 0]], 1),
        ([[1]], 0),
    )
    for grid, expected in examples:
        actual = Solution().uniquePathsWithObstacles(grid)
        print(f"grid={grid}: expected={expected}, actual={actual}")
