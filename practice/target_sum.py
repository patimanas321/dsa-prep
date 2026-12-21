# Problem: https://leetcode.com/problems/target-sum/
# Like Partition Equal Subset Sum, this reduces to a subset-sum problem.
# If P and N are the positive and negative sums, P + N = sum(nums) and
# P - N = target, so P = (sum(nums) + target) // 2.
# Count subsets that make P rather than just checking whether one exists.
class Solution:
    def findTargetSumWays(self, nums: list[int], target: int) -> int:
        total = sum(nums)
        if abs(target) > total or (total + target) % 2:
            return 0

        return self.countSubsetSum(nums, (total + target) // 2)

    def countSubsetSum(self, nums: list[int], subset_sum: int) -> int:
        dp = [0] * (subset_sum + 1)
        dp[0] = 1

        for num in nums:
            # Go backwards so each number is used only once.
            for t in range(subset_sum, num - 1, -1):
                skip = dp[t]
                take = dp[t - num]
                dp[t] = skip + take

        return dp[subset_sum]


class Solution2D:
    def findTargetSumWays(self, nums: list[int], target: int) -> int:
        total = sum(nums)
        if abs(target) > total or (total + target) % 2:
            return 0

        return self.countSubsetSum(nums, (total + target) // 2)

    def countSubsetSum(self, nums: list[int], subset_sum: int) -> int:
        n = len(nums)
        dp = [[0] * (subset_sum + 1) for _ in range(n + 1)]
        dp[0][0] = 1

        for i in range(1, n + 1):
            num = nums[i - 1]
            # Include zero: each zero doubles the number of ways.
            for t in range(subset_sum + 1):
                skip = dp[i - 1][t]
                take = 0
                if num <= t:
                    take = dp[i - 1][t - num]
                dp[i][t] = skip + take

        return dp[n][subset_sum]


if __name__ == "__main__":
    examples = (
        ([1, 1, 1, 1, 1], 3, 5),
        ([1], 1, 1),
        ([0, 0, 1], 1, 4),
    )
    for nums, target, expected in examples:
        actual = Solution().findTargetSumWays(nums, target)
        print(f"nums={nums}, target={target}: expected={expected}, actual={actual}")
