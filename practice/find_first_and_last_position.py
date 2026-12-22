# Problem: https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/
class Solution:
    # Time: O(log n); extra space: O(1).
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        start = self.getFirstOccurance(nums, target)
        if start == -1:
            return [-1, -1]

        end = self.getLastOccurance(nums, target)
        return [start, end]

    def getFirstOccurance(self, nums: list[int], target: int) -> int:
        start = 0
        end = len(nums) - 1

        while start <= end:
            mid = start + (end - start) // 2
            if nums[mid] == target and (mid == 0 or nums[mid - 1] < target):
                return mid
            elif nums[mid] >= target:
                end = mid - 1
            else:
                start = mid + 1

        return -1

    def getLastOccurance(self, nums: list[int], target: int) -> int:
        start = 0
        end = len(nums) - 1

        while start <= end:
            mid = start + (end - start) // 2
            if nums[mid] == target and (mid == len(nums) - 1 or nums[mid + 1] > target):
                return mid
            elif nums[mid] <= target:
                start = mid + 1
            else:
                end = mid - 1

        return -1


if __name__ == "__main__":
    examples = (
        ([5, 7, 7, 8, 8, 10], 8, [3, 4]),
        ([5, 7, 7, 8, 8, 10], 6, [-1, -1]),
        ([], 0, [-1, -1]),
    )
    for nums, target, expected in examples:
        print(f"nums={nums}, target={target}: expected={expected}")
        print(f"actual={Solution().searchRange(nums, target)}")
