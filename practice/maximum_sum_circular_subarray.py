# Problem: https://leetcode.com/problems/maximum-sum-circular-subarray/
class Solution:
    def maxSubarraySumCircular(self, nums: list[int]) -> int:
        """Compare the best non-wrapping and wrapping subarrays.

        A wrapping subarray takes elements from the end and then the beginning
        of the array. Everything it leaves out forms a contiguous subarray in
        the middle. To maximize the wrapping sum, leave out the minimum-sum
        subarray: wrapping sum = total sum - minimum subarray sum.

        Example: nums = [5, -3, 5]
        - The ordinary maximum is 7, from [5, -3, 5].
        - The total is 7 and the minimum subarray is [-3], with sum -3.
        - Removing [-3] leaves [5] at the end and [5] at the beginning.
          They are adjacent in the circle, so the wrapping sum is 7 - (-3)
          = 10. The answer is max(7, 10) = 10.

        Track currentMax and currentMin as the largest and smallest subarray
        sums ending at each position. For each number, either start a new
        subarray or extend the previous one; bestMax and bestMin remember
        the best extremes seen over all positions.

        For an all-negative array such as [-3, -2, -3], the minimum subarray
        is the whole array. Subtracting it gives 0, but that would select
        nothing, which is not allowed. Return the ordinary maximum, -2.

        Time: O(n); extra space: O(1).
        """
        total = nums[0]

        currentMax = nums[0]
        bestMax = nums[0]

        currentMin = nums[0]
        bestMin = nums[0]

        for i in range(1, len(nums)):
            num = nums[i]
            total += num
            currentMax = max(num, currentMax + num)
            bestMax = max(bestMax, currentMax)
            currentMin = min(num, currentMin + num)
            bestMin = min(bestMin, currentMin)

        # Excluding the entire array would leave an invalid empty subarray.
        if bestMax < 0:
            return bestMax
        return max(bestMax, total - bestMin)


if __name__ == "__main__":
    examples = (
        ([1, -2, 3, -2], 3),
        ([5, -3, 5], 10),
        ([-3, -2, -3], -2),
    )
    for nums, expected in examples:
        print(f"nums={nums}: expected={expected}")
        print(f"actual={Solution().maxSubarraySumCircular(nums)}")
