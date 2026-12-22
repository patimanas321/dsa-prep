# Problem: https://leetcode.com/problems/binary-search/
class Solution:
    def search(self, nums: list[int], target: int) -> int:
        start = 0
        end = len(nums) - 1

        while start <= end:
            mid = start + (end - start) // 2

            if nums[mid] == target:
                return mid

            elif nums[mid] > target:
                end = mid - 1
            else:
                start = mid + 1

        return -1


if __name__ == "__main__":
    examples = (
        ([-1, 0, 3, 5, 9, 12], 9, 4),
        ([-1, 0, 3, 5, 9, 12], 2, -1),
    )
    for nums, target, expected in examples:
        print(f"nums={nums}, target={target}: expected={expected}")
        print(f"actual={Solution().search(nums, target)}")
