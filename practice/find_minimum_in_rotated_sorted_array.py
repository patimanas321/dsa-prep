# Problem: https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/
class Solution:
    def findMin(self, nums: list[int]) -> int:
        start = 0
        end = len(nums) - 1

        while start <= end:
            mid = start + (end - start) // 2

            if nums[mid] < nums[mid - 1]:
                return nums[mid]
            elif nums[mid] > nums[end]:
                start = mid + 1
            else:
                end = mid - 1

        # If no pivot is found, the minimum is at index 0.
        return nums[0]


if __name__ == "__main__":
    examples = (
        ([3, 4, 5, 1, 2], 1),
        ([4, 5, 6, 7, 0, 1, 2], 0),
        ([11, 13, 15, 17], 11),
    )
    for nums, expected in examples:
        print(f"nums={nums}: expected={expected}")
        print(f"actual={Solution().findMin(nums)}")
