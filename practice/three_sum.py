# Problem: https://leetcode.com/problems/3sum/


class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        # sort the array
        nums.sort()
        triplets = []

        for i, num in enumerate(nums):
            if num > 0:
                break
            # ignore duplicate
            if i > 0 and num == nums[i - 1]:
                continue

            left = i + 1
            right = len(nums) - 1

            while left < right:
                total = num + nums[left] + nums[right]
                if total < 0:
                    left = left + 1
                elif total > 0:
                    right = right - 1
                else:
                    triplets.append([num, nums[left], nums[right]])
                    left = left + 1
                    right = right - 1

                    while left < right and nums[left] == nums[left - 1]:
                        left = left + 1
                    while left < right and nums[right] == nums[right + 1]:
                        right = right - 1

        return triplets



if __name__ == "__main__":
    examples = (
        ([-1, 0, 1, 2, -1, -4], [[-1, -1, 2], [-1, 0, 1]]),
        ([0, 1, 1], []),
        ([0, 0, 0], [[0, 0, 0]]),
    )
    for values, expected in examples:
        print(f"{Solution().threeSum(values)} (expected {expected})")
