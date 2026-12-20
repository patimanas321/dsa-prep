# Problem: https://leetcode.com/problems/longest-consecutive-sequence/


class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        num_set = set(nums)
        longest = 0

        for num in num_set:
            if num - 1 not in num_set:
                current = num
                current_length = 1
                while current + 1 in num_set:
                    current += 1
                    current_length += 1
                longest = max(longest, current_length)

        return longest



def main() -> None:
    examples = (
        ([100, 4, 200, 1, 3, 2], 4),
        ([0, 3, 7, 2, 5, 8, 4, 6, 0, 1], 9),
        ([], 0),
        ([-1_000_000_000, 1_000_000_000], 1),
    )
    solution = Solution()
    for nums, expected in examples:
        result = solution.longestConsecutive(nums)
        print(f"nums={nums}: {result} (expected {expected})")


if __name__ == "__main__":
    main()
