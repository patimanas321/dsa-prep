# Problem: https://leetcode.com/problems/insert-interval/


class Solution:
    # Time: O(n); extra space: O(1), excluding the output.
    def insert(
        self, intervals: list[list[int]], newInterval: list[int]
    ) -> list[list[int]]:
        n = len(intervals)
        result = []
        i = 0
        newStart, newEnd = newInterval

        # Add intervals completely before the new interval.
        while i < n and intervals[i][1] < newStart:
            result.append(intervals[i])
            i += 1

        # Merge every interval that overlaps or touches it.
        while i < n and intervals[i][0] <= newEnd:
            newStart = min(newStart, intervals[i][0])
            newEnd = max(newEnd, intervals[i][1])
            i += 1

        result.append([newStart, newEnd])

        # Add intervals completely after the merged interval.
        while i < n:
            result.append(intervals[i])
            i += 1

        return result


if __name__ == "__main__":
    examples = (
        ([[1, 3], [6, 9]], [2, 5], [[1, 5], [6, 9]]),
        (
            [[1, 2], [3, 5], [6, 7], [8, 10], [12, 16]],
            [4, 8],
            [[1, 2], [3, 10], [12, 16]],
        ),
        ([], [5, 7], [[5, 7]]),
    )
    for intervals, new_interval, expected in examples:
        print(f"intervals={intervals}, newInterval={new_interval}: expected={expected}")
        print(f"actual={Solution().insert(intervals, new_interval)}")
