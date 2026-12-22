# Problem: https://leetcode.com/problems/merge-intervals/


class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        intervals.sort()

        res = []
        currFrom, currTo = intervals[0]

        for nxtFrom, nxtTo in intervals[1:]:
            if currTo < nxtFrom:              # no overlap
                res.append([currFrom, currTo])
                currFrom, currTo = nxtFrom, nxtTo
            else:
                currFrom = min(currFrom, nxtFrom) # not necessary - as currFrom will always be smaller after sort
                currTo = max(currTo, nxtTo)

        res.append([currFrom, currTo])

        return res

if __name__ == "__main__":
    examples = (
        ([[1, 3], [2, 6], [8, 10], [15, 18]], [[1, 6], [8, 10], [15, 18]]),
        ([[1, 4], [4, 5]], [[1, 5]]),
        ([[4, 7], [1, 4]], [[1, 7]]),
    )
    for intervals, expected in examples:
        print(f"intervals={intervals}: expected={expected}")
        print(f"actual={Solution().merge(intervals)}")
