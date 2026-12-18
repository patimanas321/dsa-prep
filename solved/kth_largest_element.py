import heapq


def find_kth_largest(nums: list[int], k: int) -> int:
    heap = nums[:k]
    heapq.heapify(heap)

    for number in nums[k:]:
        if number > heap[0]:
            heapq.heapreplace(heap, number)

    return heap[0]


if __name__ == "__main__":
    for nums, k in (
            ([3, 2, 1, 5, 6, 4], 2),
            ([3, 2, 3, 1, 2, 4, 5, 5, 6], 4),
        ):
            print(find_kth_largest(nums, k))
