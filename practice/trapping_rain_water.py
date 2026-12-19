# Problem: https://leetcode.com/problems/trapping-rain-water/

class Solution:
    def trap(self, heights: list[int]) -> int:
        left = 0
        right = len(heights) - 1
        left_maximum = 0
        right_maximum = 0
        trapped_water = 0

        while left < right:
            # The shorter side determines which pointer can safely move inward.
            if heights[left] <= heights[right]:
                left_maximum = max(left_maximum, heights[left])
                trapped_water = trapped_water + left_maximum - heights[left]
                left = left + 1
            else:
                right_maximum = max(right_maximum, heights[right])
                trapped_water = trapped_water + right_maximum - heights[right]
                right = right - 1

        return trapped_water


if __name__ == "__main__":
    height = [4, 2, 0, 3, 2, 5]
    print(Solution().trap(height))
