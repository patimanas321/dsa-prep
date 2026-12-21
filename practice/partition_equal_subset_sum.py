# Problem: https://leetcode.com/problems/partition-equal-subset-sum/
# Split into equal sums by finding a subset totaling half of the sum.
# If the total is odd, an equal partition is impossible.
class Solution:
    def canPartition(self, nums: list[int]) -> bool:
        total = sum(nums)
        if total % 2:
            return False

        return self.targetSum(nums, total // 2)

    def targetSum(self, nums: list[int], target: int) -> bool:
        dp = [False] * (target + 1)
        dp[0] = True

        for num in nums:
            # Go backwards so this number cannot be used more than once.
            for t in range(target, num - 1, -1):
                skip = dp[t]
                take = dp[t - num]
                dp[t] = take or skip

        return dp[target]


class Solution2D:
    def canPartition(self, nums: list[int]) -> bool:
        total = sum(nums)
        if total % 2:
            return False

        return self.targetSum(nums, total // 2)

    def targetSum(self, nums: list[int], target: int) -> bool:
        n = len(nums)
        dp = [[False] * (target + 1) for _ in range(n + 1)]
        for i in range(n + 1):
            dp[i][0] = True

        for i in range(1, n + 1):
            num = nums[i - 1]
            for t in range(1, target + 1):
                skip = dp[i - 1][t]
                take = False
                if num <= t:
                    take = dp[i - 1][t - num]

                dp[i][t] = take or skip

        return dp[n][target]


if __name__ == "__main__":
    examples = (
        ([1, 5, 11, 5], True),
        ([1, 2, 3, 5], False),
        ([1, 2, 5], False),
    )
    for nums, expected in examples:
        actual = Solution().canPartition(nums)
        print(f"nums={nums}: expected={expected}, actual={actual}")
