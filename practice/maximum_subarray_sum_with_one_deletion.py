# Problem: https://leetcode.com/problems/maximum-subarray-sum-with-one-deletion/
class Solution:
    def maximumSum(self, arr: list[int]) -> int:
        """Track the best subarray ending here with and without a deletion.

        For the deletion-allowed state, either start at the current number,
        extend the previous state, or delete the current number and keep the
        previous no-deletion sum. Update it before changing the latter.

        For [1, -2, 0, 3], deleting -2 lets [1, 0, 3] reach 4.
        The first element initializes both states so the result stays nonempty.

        Time: O(n); extra space: O(1).
        """
        withoutDeletion = arr[0]
        withDeletion = arr[0]
        best = arr[0]

        for i in range(1, len(arr)):
            num = arr[i]
            withDeletion = max(num, withDeletion + num, withoutDeletion)
            withoutDeletion = max(num, withoutDeletion + num)
            best = max(best, withoutDeletion, withDeletion)

        return best


if __name__ == "__main__":
    examples = (
        ([1, -2, 0, 3], 4),
        ([1, -2, -2, 3], 3),
        ([-1, -1, -1, -1], -1),
    )
    for arr, expected in examples:
        print(f"arr={arr}: expected={expected}")
        print(f"actual={Solution().maximumSum(arr)}")
