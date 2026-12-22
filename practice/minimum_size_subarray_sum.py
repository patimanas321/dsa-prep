# Problem: https://leetcode.com/problems/minimum-size-subarray-sum/
from math import inf


class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        n = len(nums)
        minLength = inf

        rem = target  # target minus the current window sum

        start = 0
        end = 0

        while end < n:
            rem = rem - nums[end]
            while rem <= 0:
                minLength = min(minLength, end - start + 1)
                rem = rem + nums[start]
                start = start + 1
            end = end + 1

        return minLength if minLength <= n else 0


if __name__ == "__main__":
    examples = (
        (7, [2, 3, 1, 2, 4, 3], 2),
        (4, [1, 4, 4], 1),
        (11, [1, 1, 1, 1, 1, 1, 1, 1], 0),
    )
    for target, nums, expected in examples:
        print(f"target={target}, nums={nums}: expected={expected}")
        print(f"actual={Solution().minSubArrayLen(target, nums)}")
