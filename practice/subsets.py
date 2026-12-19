# Problem: https://leetcode.com/problems/subsets/
class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        n = len(nums)

        def traverse(i: int, current: list[int]) -> list[list[int]]:
            if i == n:
                return [current]

            skip = traverse(i + 1, current)
            take = traverse(i + 1, current + [nums[i]])

            return skip + take

        return traverse(0, [])


if __name__ == "__main__":
    # Expected: all subsets of [1, 2, 3], then [[], [0]] (order may vary).
    for nums in ([1, 2, 3], [0]):
        print(f"nums={nums}: {Solution().subsets(nums)}")
