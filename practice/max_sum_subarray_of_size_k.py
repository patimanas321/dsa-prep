# Problem: https://www.geeksforgeeks.org/problems/max-sum-subarray-of-size-k5313/1
class Solution:
    def maxSubarraySum(self, arr: list[int], k: int) -> int:
        n = len(arr)
        sum = 0
        for i in range(k):
            sum = sum + arr[i]

        maxSum = sum
        for i in range(k, n):
            sum = sum + arr[i]
            sum = sum - arr[i-k]
            maxSum = max(maxSum, sum)

        return maxSum



if __name__ == "__main__":
    examples = (
        ([100, 200, 300, 400], 2, 700),
        ([1, 4, 2, 10, 23, 3, 1, 0, 20], 4, 39),
    )
    for arr, k, expected in examples:
        print(f"arr={arr}, k={k}: expected={expected}")
        print(f"actual={Solution().maxSubarraySum(arr, k)}")
