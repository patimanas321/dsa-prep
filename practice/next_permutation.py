# Problem: https://leetcode.com/problems/next-permutation/

# Approach:
# 1. Find the rightmost pivot where nums[i] < nums[i + 1].
# 2. If a pivot exists, swap it with the rightmost value greater than it.
#    The suffix is non-increasing, so this is the smallest valid successor.
# 3. Reverse the suffix after the pivot to put it in ascending order. If no
#    pivot exists, reverse the entire list to wrap to the smallest permutation.
#
# Time: O(n). Extra space: O(1).


class Solution:
    def nextPermutation(self, nums: list[int]) -> None:
        pivot = len(nums) - 2
        while pivot >= 0 and nums[pivot] >= nums[pivot + 1]:
            pivot -= 1

        if pivot >= 0:
            successor = len(nums) - 1
            while nums[successor] <= nums[pivot]:
                successor -= 1

            nums[pivot], nums[successor] = nums[successor], nums[pivot]

        left = pivot + 1
        right = len(nums) - 1
        while left < right:
            nums[left], nums[right] = nums[right], nums[left]
            left += 1
            right -= 1


if __name__ == "__main__":
    examples = (
        ([1, 2, 3], [1, 3, 2]),
        ([3, 2, 1], [1, 2, 3]),
        ([1, 1, 5], [1, 5, 1]),
    )
    for values, expected in examples:
        nums = values.copy()
        Solution().nextPermutation(nums)
        print(f"{nums} (expected {expected})")
