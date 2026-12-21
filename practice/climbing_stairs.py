# Problem: https://leetcode.com/problems/climbing-stairs/
class Solution:
    # DP
    def climbStairs(self, n: int) -> int:
        if n == 0:
            return 1

        dp = [0] * (n + 1)
        dp[0] = 1
        dp[1] = 1

        for i in range(2, n + 1):
            dp[i] = dp[i - 1] + dp[i - 2]

        return dp[n]


class SolutionOptimal:
    # Keep only the previous two values. Time: O(n), space: O(1).
    def climbStairs(self, n: int) -> int:
        prev2 = 1
        prev1 = 1

        for i in range(2, n + 1):
            current = prev1 + prev2
            prev2 = prev1
            prev1 = current

        return prev1


class SolutionRecursive:
    def climbStairs(self, n: int) -> int:
        if n == 0:
            return 1
        if n < 0:
            return 0

        return self.climbStairs(n - 1) + self.climbStairs(n - 2)


if __name__ == "__main__":
    # Expected output:
    # n=1: 1
    # n=2: 2
    # n=3: 3
    # n=5: 8
    for n in (1, 2, 3, 5):
        print(f"n={n}: {Solution().climbStairs(n)}")
