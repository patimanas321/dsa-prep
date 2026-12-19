"""
Remember this as ordinary binary search with one extra step:
find which half is sorted. If the target is in that half, use ordinary binary
search there; otherwise discard that half.
"""

# Problem: https://leetcode.com/problems/search-in-rotated-sorted-array/

class Solution:
    def search(self, nums: list[int], target: int) -> int:
        left = 0
        right = len(nums) - 1

        while left <= right:
            mid = left + (right - left) // 2
            if nums[mid] == target:
                return mid

            # Record the sorted interval and the other interval as inclusive bounds.
            if nums[left] <= nums[mid]:
                sorted_half = (left, mid)
                other_half = (mid + 1, right)
            else:
                sorted_half = (mid, right)
                other_half = (left, mid - 1)

            # if target falls in sorted range - binary search and find it
            sorted_start, sorted_end = sorted_half
            if nums[sorted_start] <= target <= nums[sorted_end]:
                return self._binary_search(
                    nums, sorted_start, sorted_end, target
                )
            else:
                left, right = other_half

        return -1

    def _binary_search(
        self, nums: list[int], left: int, right: int, target: int
    ) -> int:
        # Standard binary search on a sorted range:
        # nums[mid] < target -> left = mid + 1
        # nums[mid] > target -> right = mid - 1
        while left <= right:
            mid = left + (right - left) // 2
            if nums[mid] == target:
                return mid
            if nums[mid] < target:
                left = mid + 1
            else:
                right = mid - 1

        return -1


if __name__ == "__main__":
    solution = Solution()
    print(solution.search([4, 5, 6, 7, 0, 1, 2], 0))
    print(solution.search([4, 5, 6, 7, 0, 1, 2], 3))
    print(solution.search([1], 0))
