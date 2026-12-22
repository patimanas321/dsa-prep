# Problem: https://leetcode.com/problems/maximum-absolute-sum-of-any-subarray/

class Solution:
    def maxAbsoluteSum(self, nums: list[int]) -> int:
        """
        Track both extremes of subarray sums ending at each index.

        A large negative sum can have the largest absolute value, so ordinary
        Kadane's maximum alone is not enough. For each number, currentMax is
        the largest sum ending there and currentMin is the smallest.

        Each state either starts a new subarray at the current number or
        extends the corresponding subarray ending at the previous index.
        Compare both extremes with best to keep the largest absolute sum seen.

        For example, [2, -5, 1, -4] has a minimum subarray sum of -8 from
        [-5, 1, -4], whose absolute value is 8.

        Time: O(n); extra space: O(1).
        """
        best = abs(nums[0])
        currentMax = nums[0]
        currentMin = nums[0]

        for i in range(1, len(nums)):
            num = nums[i]
            currentMax = max(num, currentMax + num)
            currentMin = min(num, currentMin + num)
            best = max(best, abs(currentMax), abs(currentMin))

        return best


if __name__ == "__main__":
    examples = (
        ([1, -3, 2, 3, -4], 5),
        ([2, -5, 1, -4, 3, -2], 8),
    )
    for nums, expected in examples:
        print(f"nums={nums}: expected={expected}")
        print(f"actual={Solution().maxAbsoluteSum(nums)}")
