# Problem: https://leetcode.com/problems/non-overlapping-intervals/


class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:
        intervals.sort()

        count = 0
        _, prevEnd = intervals[0]

        for i in range(1, len(intervals)):
            currStart, currentEnd = intervals[i]

            if currStart < prevEnd:
                count = count + 1
                prevEnd = min(prevEnd, currentEnd)
            else:
                prevEnd = currentEnd

        return count


if __name__ == "__main__":
    examples = (
        ([[1, 2], [2, 3], [3, 4], [1, 3]], 1),
        ([[1, 2], [1, 2], [1, 2]], 2),
        ([[1, 2], [2, 3]], 0),
    )
    for intervals, expected in examples:
        print(f"intervals={intervals}: expected={expected}")
        print(f"actual={Solution().eraseOverlapIntervals(intervals)}")
