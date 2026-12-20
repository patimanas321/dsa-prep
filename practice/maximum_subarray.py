# Problem: https://leetcode.com/problems/maximum-subarray/
class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        n = len(nums)
        current = nums[0]
        best = nums[0]

        for i in range(1, n):
            num = nums[i]
            current = max(num, current + num)
            best = max(best, current)

        return best


def main() -> None:
    examples = (
        ([-2, 1, -3, 4, -1, 2, 1, -5, 4], 6),
        ([1], 1),
        ([5, 4, -1, 7, 8], 23),
    )
    solution = Solution()
    for nums, expected in examples:
        result = solution.maxSubArray(nums)
        print(f"nums={nums}: {result} (expected {expected})")


if __name__ == "__main__":
    main()
