# Problem: https://leetcode.com/problems/unique-paths/
class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        dp = [[0] * (n + 1) for _ in range(m + 1)]
        # Seed above the start so dp[1][1] gets one path; dp[1][0] also works.
        dp[0][1] = 1

        for i in range(1, m + 1):
            for j in range(1, n + 1):
                dp[i][j] = dp[i - 1][j] + dp[i][j - 1]

        return dp[m][n]


class SolutionRecursive:
    def uniquePathsRecursive(self, m: int, n: int) -> int:
        def move(i: int, j: int) -> int:
            if (i, j) == (m-1, n-1):
                return 1

            if i>(m-1) or j>(n-1):
                return 0

            return move(i+1, j) + move(i, j + 1)

        return move(0, 0)


if __name__ == "__main__":
    examples = (
        (3, 7, 28),
        (3, 2, 3),
        (1, 1, 1),
    )
    for m, n, expected in examples:
        actual = Solution().uniquePaths(m, n)
        print(f"m={m}, n={n}: expected={expected}, actual={actual}")
