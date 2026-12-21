# Problem: https://leetcode.com/problems/house-robber-ii/
class Solution:
    def rob(self, nums: list[int]) -> int:
        if not nums:
            return 0
        if len(nums) == 1:
            return max(0, nums[0])

        def rob_line(houses: list[int]) -> int:
            n = len(houses)
            dp = [0] * (n + 1)
            dp[n - 1] = max(0, houses[n - 1])

            for i in range(n - 2, -1, -1):
                skip = dp[i + 1]
                take = houses[i] + dp[i + 2]
                dp[i] = max(skip, take)

            return dp[0]

        # The first and last houses are adjacent, so exclude one in each case.
        return max(rob_line(nums[:-1]), rob_line(nums[1:]))


class SolutionOptimal:
    # Use index ranges rather than slices to keep extra space O(1).
    def rob(self, nums: list[int]) -> int:
        if not nums:
            return 0
        if len(nums) == 1:
            return max(0, nums[0])

        def rob_line(start: int, end: int) -> int:
            next_one = 0
            next_two = 0

            for i in range(end - 1, start - 1, -1):
                skip = next_one
                take = nums[i] + next_two
                current = max(skip, take)
                next_two = next_one
                next_one = current

            return next_one

        return max(rob_line(0, len(nums) - 1), rob_line(1, len(nums)))


if __name__ == "__main__":
    examples = (
        ([2, 3, 2], 3),
        ([1, 2, 3, 1], 4),
        ([1, 2, 3], 3),
    )
    for nums, expected in examples:
        actual = Solution().rob(nums)
        print(f"nums={nums}: expected={expected}, actual={actual}")
