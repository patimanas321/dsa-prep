# Problem: https://leetcode.com/problems/find-peak-element/
from math import inf


class Solution:
    def findPeakElement(self, nums: list[int]) -> int:
        start = 0
        end = len(nums) - 1

        while start <= end:
            mid = start + (end - start) // 2

            left = nums[mid - 1] if mid > 0 else -inf
            right = nums[mid + 1] if mid < (len(nums) - 1) else -inf

            if left < nums[mid] > right:
                return mid
            elif left > nums[mid]:
                end = mid - 1
            else:
                start = mid + 1

        return start


if __name__ == "__main__":
    examples = (
        ([1, 2, 3, 1], [2]),
        ([1, 2, 1, 3, 5, 6, 4], [1, 5]),
    )
    for nums, expected in examples:
        print(f"nums={nums}: expected one of {expected}")
        print(f"actual={Solution().findPeakElement(nums)}")
