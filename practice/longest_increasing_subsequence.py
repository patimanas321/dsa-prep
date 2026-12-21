# Problem: https://leetcode.com/problems/longest-increasing-subsequence/
from bisect import bisect_left
from functools import lru_cache


class Solution:
    # Bottom-up DP: O(n^2) time, O(n) space.
    def lengthOfLIS(self, nums: list[int]) -> int:
        n = len(nums)
        dp = [1] * n

        # Work backward so the lengths for later indices are already known.
        for i in range(n - 2, -1, -1):
            for j in range(i + 1, n):
                if nums[i] < nums[j]:
                    # Extend the subsequence starting at j with nums[i].
                    dp[i] = max(dp[i], 1 + dp[j])

        return max(dp, default=0)


class SolutionOptimal:
    # Binary search: O(n log n) time, O(n) space.
    def lengthOfLIS(self, nums: list[int]) -> int:
        # tails[i] is the smallest tail of an increasing subsequence of length i + 1.
        tails: list[int] = []
        for num in nums:
            index = bisect_left(tails, num)
            if index == len(tails):
                tails.append(num)
            else:
                tails[index] = num
        return len(tails)


class SolutionRecursive:
    # Recursive memoization: O(n^2) time, O(n) space.
    def lengthOfLISRecursive(self, nums: list[int]) -> int:
        n = len(nums)

        # Find the longest increasing subsequence starting at this index.
        @lru_cache(maxsize=None)
        def recurse(index: int) -> int:
            currMax = 1
            for i in range(index + 1, n):
                if nums[i] > nums[index]:
                    currMax = max(currMax, 1 + recurse(i))

            return currMax

        # The longest subsequence can start at any index.
        longest = 0
        for i in range(n):
            longest = max(longest, recurse(i))

        return longest


def main() -> None:
    examples = (
        ([10, 9, 2, 5, 3, 7, 101, 18], 4),
        ([0, 1, 0, 3, 2, 3], 4),
        ([7, 7, 7, 7, 7, 7, 7], 1),
    )
    solution = Solution()
    for nums, expected in examples:
        recursive_result = SolutionRecursive().lengthOfLISRecursive(nums)
        dp_result = solution.lengthOfLIS(nums)
        binary_search_result = SolutionOptimal().lengthOfLIS(nums)
        print(
            f"nums={nums}: recursive={recursive_result}, DP={dp_result}, "
            f"binary search={binary_search_result} "
            f"(expected {expected})"
        )


if __name__ == "__main__":
    main()
