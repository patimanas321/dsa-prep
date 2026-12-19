"""
For each index, the answer is the product of all values to its left times
the product of all values to its right. The first pass stores left products
in the output, and the reverse pass multiplies in running right products.
This avoids division and uses O(n) time with O(1) extra space, excluding the
output list.
"""

# Problem: https://leetcode.com/problems/product-of-array-except-self/

class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        n = len(nums)
        result = [1] * n

        # Store each index's left-side product in the output array.
        prefix = 1
        for i in range(n):
            result[i] = prefix
            prefix *= nums[i]

        # Multiply by each index's right-side product, reusing the output array.
        suffix = 1
        for i in range(n - 1, -1, -1):
            result[i] *= suffix
            suffix *= nums[i]

        return result

    # Prefix/suffix arrays use O(n) auxiliary space:
    # def productExceptSelf(self, nums: list[int]) -> list[int]:
    #     n = len(nums)
    #     left_products = [1] * n
    #     right_products = [1] * n
    #
    #     product = 1
    #     for i, num in enumerate(nums):
    #         left_products[i] = product
    #         product *= num
    #
    #     product = 1
    #     for i in range(n - 1, -1, -1):
    #         right_products[i] = product
    #         product *= nums[i]
    #
    #     return [
    #         left_products[i] * right_products[i]
    #         for i in range(n)
    #     ]


if __name__ == "__main__":
    for nums in ([1, 2, 3, 4], [-1, 1, 0, -3, 3]):
        print(Solution().productExceptSelf(nums))
