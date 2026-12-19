# Problem: https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/


class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        left = 0
        right = len(nums) - 1

        while left < right:
            sum = nums[left] + nums[right]
            if sum > target:
                right = right - 1
            elif sum < target:
                left = left + 1
            else:
                return [left + 1, right + 1]

        return []


if __name__ == "__main__":
    examples = (
        ([2, 7, 11, 15], 9, [1, 2]),
        ([2, 3, 4], 6, [1, 3]),
        ([-1, 0], -1, [1, 2]),
    )
    for numbers, target, expected in examples:
        print(f"{Solution().twoSum(numbers, target)} (expected {expected})")
