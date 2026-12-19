# Problem: https://leetcode.com/problems/container-with-most-water/


class Solution:
    def maxArea(self, heights: list[int]) -> int:
        left = 0
        right = len(heights) - 1
        max_area = 0

        while left < right:
            area = min(heights[left], heights[right]) * (right - left)
            max_area = max(max_area, area)

            if heights[left] < heights[right]:
                left = left + 1
            else:
                right = right - 1

        return max_area

if __name__ == "__main__":
    examples = (
        ([1, 8, 6, 2, 5, 4, 8, 3, 7], 49),
        ([1, 1], 1),
    )
    for heights, expected in examples:
        print(f"{Solution().maxArea(heights)} (expected {expected})")
