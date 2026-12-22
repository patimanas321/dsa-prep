# Problem: https://leetcode.com/problems/trapping-rain-water/

class Solution:
    # Time: O(n); extra space: O(1).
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


class SolutionPrefixSuffix:
    # Time: O(n); extra space: O(n).
    def trap(self, heights: list[int]) -> int:
        n = len(heights)
        result = 0
        prevGreater = self.findPrevGreater(heights)
        nextGreater = self.findNextGreater(heights)

        for i in range(n):
            height = heights[i]
            prev = prevGreater[i]
            nextHeight = nextGreater[i]

            result += min(prev, nextHeight) - height

        return result

    def findPrevGreater(self, heights: list[int]) -> list[int]:
        greatest = 0
        res = []
        for height in heights:
            greatest = max(greatest, height)
            res.append(greatest)
        return res

    def findNextGreater(self, heights: list[int]) -> list[int]:
        greatest = 0
        n = len(heights)
        res = [0] * n
        for i in range(n - 1, -1, -1):
            greatest = max(greatest, heights[i])
            res[i] = greatest
        return res


if __name__ == "__main__":
    height = [4, 2, 0, 3, 2, 5]
    print(Solution().trap(height))
