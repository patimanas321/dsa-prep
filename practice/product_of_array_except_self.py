"""
For each index, the answer is the product of all values to its left times
the product of all values to its right. Both approaches avoid division.
"""

# Problem: https://leetcode.com/problems/product-of-array-except-self/

class Solution:
    # Time: O(n); extra space: O(n), excluding output.
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        n = len(nums)
        left_products = [1] * n
        right_products = [1] * n

        product = 1
        for i, num in enumerate(nums):
            left_products[i] = product
            product *= num

        product = 1
        for i in range(n - 1, -1, -1):
            right_products[i] = product
            product *= nums[i]

        return [
            left_products[i] * right_products[i]
            for i in range(n)
        ]


class SolutionOptimal:
    # Time: O(n); extra space: O(1), excluding output.
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        n = len(nums)
        result = []

        # Store each index's left-side product in the output array.
        prefix = 1
        for num in nums:
            result.append(prefix)
            prefix *= num

        # Multiply by each index's right-side product, reusing the output array.
        suffix = 1
        for i in range(n - 1, -1, -1):
            result[i] *= suffix
            suffix *= nums[i]

        return result

if __name__ == "__main__":
    for nums in ([1, 2, 3, 4], [-1, 1, 0, -3, 3]):
        print(Solution().productExceptSelf(nums))
        print(SolutionOptimal().productExceptSelf(nums))
