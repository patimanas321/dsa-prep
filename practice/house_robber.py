# Problem: https://leetcode.com/problems/house-robber/
class Solution:
    def rob(self, nums: list[int]) -> int:
        if not nums:
            return 0

        n = len(nums)
        dp = [0] * (n + 1)
        dp[n - 1] = max(0, nums[n - 1])
        dp[n] = 0

        for i in range(n - 2, -1, -1):
            num = nums[i]
            skip = dp[i + 1]
            take = num + dp[i + 2]
            dp[i] = max(skip, take)

        return dp[0]


class SolutionOptimal:
    # Keep only the answers for the next two houses. Time: O(n), space: O(1).
    def rob(self, nums: list[int]) -> int:
        next_one = 0
        next_two = 0

        for i in range(len(nums) - 1, -1, -1):
            skip = next_one
            take = nums[i] + next_two
            current = max(skip, take)
            next_two = next_one
            next_one = current

        return next_one

if __name__ == "__main__":
    examples = (
        ([1, 2, 3, 1], 4),
        ([2, 7, 9, 3, 1], 12),
        ([2, 1, 1, 2], 4),
    )
    for nums, expected in examples:
        actual = Solution().rob(nums)
        print(f"nums={nums}: expected={expected}, actual={actual}")
