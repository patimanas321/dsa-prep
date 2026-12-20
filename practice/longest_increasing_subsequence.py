# Problem: https://leetcode.com/problems/longest-increasing-subsequence/
from functools import lru_cache


class Solution:
    # RECURSIVE
    def lengthOfLIS(self, nums: list[int]) -> int:
        n = len(nums)

        @lru_cache(maxsize=None)
        def recurse(index: int) -> int:
            currMax = 1
            for i in range(index + 1, n):
                if nums[i] > nums[index]:
                    currMax = max(currMax, 1 + recurse(i))

            return currMax

        #  Go over every index
        return max((recurse(i) for i in range(n)), default=0)


def main() -> None:
    examples = (
        ([10, 9, 2, 5, 3, 7, 101, 18], 4),
        ([0, 1, 0, 3, 2, 3], 4),
        ([7, 7, 7, 7, 7, 7, 7], 1),
    )
    solution = Solution()
    for nums, expected in examples:
        result = solution.lengthOfLIS(nums)
        print(f"nums={nums}: {result} (expected {expected})")


if __name__ == "__main__":
    main()
