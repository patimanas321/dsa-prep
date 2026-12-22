# Problem: https://neetcode.io/problems/meeting-schedule-ii/question?list=neetcode150
# This solution uses lists of [start, end] rather than NeetCode's Interval objects.
class Solution:
    def minMeetingRooms(self, intervals: list[list[int]]) -> int:
        startTimes = []
        endTimes = []

        for start, end in intervals:
            startTimes.append(start)
            endTimes.append(end)

        startTimes.sort()
        endTimes.sort()

        maxRooms = 0
        currentRooms = 0

        startPointer = 0
        endPointer = 0

        while startPointer < len(intervals):
            if startTimes[startPointer] < endTimes[endPointer]:
                currentRooms = currentRooms + 1
                maxRooms = max(maxRooms, currentRooms)
                startPointer = startPointer + 1
            else:
                currentRooms = currentRooms - 1
                endPointer = endPointer + 1

        return maxRooms


if __name__ == "__main__":
    # Expected output: 2, then 1
    examples = (
        [[0, 30], [5, 10], [15, 20]],
        [[7, 10], [2, 4]],
    )
    for intervals in examples:
        print(Solution().minMeetingRooms(intervals))
