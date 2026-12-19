# We use a min-heap to store only the top k elements, so the kth-largest is at the root.
# Problem: https://leetcode.com/problems/kth-largest-element-in-an-array/

import heapq


class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        # Keep the k largest values seen so far; the root is the smallest candidate.
        heap = nums[:k]
        heapq.heapify(heap)

        for number in nums[k:]:
            # Skip values below the current cutoff for the k largest.
            if number > heap[0]:
                # Replace the cutoff while keeping the heap at size k.
                heapq.heapreplace(heap, number)

        # The smallest of the k largest values is the kth-largest overall.
        return heap[0]


if __name__ == "__main__":
    # Print the result for each example input.
    for nums, k in (
        ([3, 2, 1, 5, 6, 4], 2),
        ([3, 2, 3, 1, 2, 4, 5, 5, 6], 4),
    ):
        print(Solution().findKthLargest(nums, k))
