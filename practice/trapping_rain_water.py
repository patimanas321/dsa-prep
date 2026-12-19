# Problem: https://leetcode.com/problems/trapping-rain-water/
class Solution:
    def trap(self, heights: list[int]) -> int:
        n = len(heights)
        result = 0
        prevGreater = self.findPrevGreater(heights)
        nextGreater = self.findNextGreater(heights)

        for i in range(n):
            height = heights[i]
            prev = prevGreater[i]
            next = nextGreater[i]

            result += min(prev, next) - height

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
