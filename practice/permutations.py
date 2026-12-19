# Problem: https://leetcode.com/problems/permutations/


class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        result: list[list[int]] = []
        path: list[int] = []
        used = [False] * len(nums)

        def backtrack() -> None:
            if len(path) == len(nums):
                result.append(path.copy())
                return

            for index, number in enumerate(nums):
                if used[index]:
                    continue
                used[index] = True
                path.append(number)
                backtrack()
                path.pop()
                used[index] = False

        backtrack()
        return result


if __name__ == "__main__":
    examples = ([1, 2, 3], [0], [])
    for nums in examples:
        print(f"nums={nums}: {Solution().permute(nums)}")
