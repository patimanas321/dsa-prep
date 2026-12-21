# Problem: https://www.geeksforgeeks.org/problems/subset-sum-problem-1611555638/1
class Solution:
    def isSubsetSum(self, arr: list[int], target: int) -> bool:
        dp = [False] * (target + 1)
        dp[0] = True

        for num in arr:
            # Go backwards so this number cannot be used more than once.
            for t in range(target, num - 1, -1):
                skip = dp[t]
                take = dp[t - num]
                dp[t] = take or skip

        return dp[target]


class Solution2D:
    def isSubsetSum(self, arr: list[int], target: int) -> bool:
        n = len(arr)
        dp = [[False] * (target + 1) for _ in range(n + 1)]
        for i in range(n + 1):
            dp[i][0] = True

        for i in range(1, n + 1):
            num = arr[i - 1]
            for t in range(1, target + 1):
                skip = dp[i - 1][t]
                take = False
                if num <= t:
                    take = dp[i - 1][t - num]

                dp[i][t] = take or skip

        return dp[n][target]


if __name__ == "__main__":
    examples = (
        ([3, 34, 4, 12, 5, 2], 9, True),
        ([3, 34, 4, 12, 5, 2], 30, False),
        ([3, 3], 6, True),
    )
    for arr, target, expected in examples:
        actual = Solution().isSubsetSum(arr, target)
        print(f"arr={arr}, target={target}: expected={expected}, actual={actual}")
