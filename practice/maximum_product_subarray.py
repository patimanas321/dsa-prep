# Problem: https://leetcode.com/problems/maximum-product-subarray/
#
# Track the maximum and minimum products ending at each position. A negative
# number can turn the minimum into the maximum. At each position, either start
# a new subarray or extend one of the previous products; keep the best overall.
class Solution:
    # Store the products ending at each index. Time: O(n), space: O(n).
    def maxProduct(self, nums: list[int]) -> int:
        n = len(nums)
        dp_max = [0] * n
        dp_min = [0] * n
        dp_max[0] = nums[0]
        dp_min[0] = nums[0]
        res = nums[0]

        for i in range(1, n):
            num = nums[i]
            product_max = dp_max[i - 1] * num
            product_min = dp_min[i - 1] * num

            dp_max[i] = max(num, product_max, product_min)
            dp_min[i] = min(num, product_max, product_min)
            res = max(res, dp_max[i])

        return res


class SolutionOptimal:
    # Keep only the previous products. Time: O(n), space: O(1).
    def maxProduct(self, nums: list[int]) -> int:
        current_max = nums[0]
        current_min = nums[0]
        res = nums[0]

        for i in range(1, len(nums)):
            num = nums[i]
            product_max = current_max * num
            product_min = current_min * num

            current_max = max(num, product_max, product_min)
            current_min = min(num, product_max, product_min)
            res = max(res, current_max)

        return res

if __name__ == "__main__":
    examples = (
        ([2, 3, -2, 4], 6),
        ([-2, 0, -1], 0),
        ([-2, 3, -4], 24),
    )
    for nums, expected in examples:
        actual = Solution().maxProduct(nums)
        print(f"nums={nums}: expected={expected}, actual={actual}")
