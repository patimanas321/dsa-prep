# Problem: https://leetcode.com/problems/find-pivot-index/
from collections import deque


class Solution:
    # Time: O(n); extra space: O(n).
    def pivotIndex(self, nums: list[int]) -> int:
        n = len(nums)
        sumLeft = [0] * n
        sumRight = [0] * n

        currentSum = 0
        for i in range(n):
            sumLeft[i] = currentSum
            currentSum = currentSum + nums[i]

        currentSum = 0
        for i in range(n - 1, -1, -1):
            sumRight[i] = currentSum
            currentSum = currentSum + nums[i]

        for i in range(n):
            if sumLeft[i] == sumRight[i]:
                return i

        return -1


class SolutionOptimal:
    # Time: O(n); extra space: O(1).
    def pivotIndex(self, nums: list[int]) -> int:
        total = sum(nums)
        left = 0

        for i, num in enumerate(nums):
            right = total - left - num
            if left == right:
                return i
            left += num

        return -1


if __name__ == "__main__":
    examples = (
        ([1, 7, 3, 6, 5, 6], 3),
        ([1, 2, 3], -1),
        ([2, 1, -1], 0),
    )
    for nums, expected in examples:
        print(f"nums={nums}: expected={expected}")
        print(f"actual={Solution().pivotIndex(nums)}")
        print(f"optimal={SolutionOptimal().pivotIndex(nums)}")
