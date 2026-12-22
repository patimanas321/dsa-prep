# Problem: https://neetcode.io/problems/meeting-schedule/question


class Interval:
    def __init__(self, start: int, end: int):
        self.start = start
        self.end = end


class Solution:
    def canAttendMeetings(self, intervals: list[Interval]) -> bool:
        intervals.sort(key=lambda i: i.start)
        lastEnd = None

        for interval in intervals:
            if lastEnd is not None and lastEnd > interval.start:
                return False
            else:
                lastEnd = interval.end

        return True


if __name__ == "__main__":
    examples = (
        ([(0, 30), (5, 10), (15, 20)], False),
        ([(5, 8), (9, 15)], True),
        ([(0, 8), (8, 10)], True),
    )
    for times, expected in examples:
        intervals = [Interval(start, end) for start, end in times]
        print(f"intervals={times}: expected={expected}")
        print(f"actual={Solution().canAttendMeetings(intervals)}")
