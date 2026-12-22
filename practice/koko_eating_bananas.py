# Problem: https://leetcode.com/problems/koko-eating-bananas/
import math
from typing import List


class Solution:
    # Binary search: O(n log M) time and O(1) extra space, M = max(piles).
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        result = max(piles)
        start = 1
        end = max(piles)
        while start <= end:
            mid = (start + end) // 2
            isValid = self.isValidSpeed(piles, h, mid)
            if isValid:
                result= min(result, mid)
                end = mid-1
            else:
                start = mid + 1

        return result

    def isValidSpeed(self, piles: List[int], h: int, speed: int) -> bool:
        remainingHours = h
        for pile in piles:
            remainingHours = remainingHours - math.ceil(pile / speed)

        return remainingHours >= 0


class SolutionBruteForce(Solution):
    # Brute force: O(n * M) time and O(1) extra space, M = max(piles).
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        result = max(piles)
        for i in range(max(piles)):
            isValid = self.isValidSpeed(piles, h, i + 1)
            if isValid:
                result = min(result, i + 1)

        return result


if __name__ == "__main__":
    examples = (
        ([3, 6, 7, 11], 8, 4),
        ([30, 11, 23, 4, 20], 5, 30),
        ([30, 11, 23, 4, 20], 6, 23),
    )
    for piles, h, expected in examples:
        print(f"piles={piles}, h={h}: expected={expected}")
        print(f"actual={Solution().minEatingSpeed(piles, h)}")
