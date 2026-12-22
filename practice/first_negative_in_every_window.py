# Problem: https://www.geeksforgeeks.org/problems/first-negative-integer-in-every-window-of-size-k3345/1
from collections import deque


class Solution:
    def firstNegInt(self, arr: list[int], k: int) -> list[int]:
        queue = deque()
        n = len(arr)
        res = []

        for i in range(0, n):
            if arr[i] < 0:
                queue.append(i)

            # The front of the queue is the first negative in the window.
            if i >= k-1:
                res.append(arr[queue[0]] if queue else 0)

            # Remove the outgoing index if it is at the front.
            outGoing = i - k + 1
            if queue and queue[0] == outGoing:
                queue.popleft()

        return res



if __name__ == "__main__":
    examples = (
        ([12, -1, -7, 8, -15, 30, 16, 28], 3, [-1, -1, -7, -15, -15, 0]),
        ([12, 1, 3, 5], 3, [0, 0]),
    )
    for arr, k, expected in examples:
        print(f"arr={arr}, k={k}: expected={expected}")
        print(f"actual={Solution().firstNegInt(arr, k)}")
