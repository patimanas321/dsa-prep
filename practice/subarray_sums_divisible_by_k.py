# Problem: https://leetcode.com/problems/subarray-sums-divisible-by-k/
class Solution:
    # A subarray sum is the difference between two prefix sums. If those sums
    # have the same remainder modulo k, their difference is divisible by k.
    # For example, 4 and 9 both have remainder 4 modulo 5; 9 - 4 = 5.
    # Time: O(n) expected; extra space: O(min(n, k)).
    def subarraysDivByK(self, nums: list[int], k: int) -> int:
        # The empty prefix has remainder 0, allowing subarrays starting at index 0.
        remCounter = {0: 1}
        currSum = 0
        subArrayCounter = 0
        for num in nums:
            currSum = currSum + num
            reminder = currSum % k
            # Count earlier matching prefixes before recording this one.
            subArrayCounter = subArrayCounter + remCounter.get(reminder, 0)
            remCounter[reminder] = remCounter.get(reminder, 0) + 1

        return subArrayCounter



if __name__ == "__main__":
    examples = (
        ([4, 5, 0, -2, -3, 1], 5, 7),
        ([5], 9, 0),
        ([0, 0, 0], 5, 6),
    )
    for nums, k, expected in examples:
        print(f"nums={nums}, k={k}: expected={expected}")
        print(f"actual={Solution().subarraysDivByK(nums, k)}")
