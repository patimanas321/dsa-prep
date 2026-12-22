import unittest

from practice.meeting_rooms import Interval, Solution


class MeetingRoomsTests(unittest.TestCase):
    def assert_schedule(self, times: list[tuple[int, int]], expected: bool) -> None:
        intervals = [Interval(start, end) for start, end in times]
        self.assertIs(Solution().canAttendMeetings(intervals), expected)

    def test_examples(self) -> None:
        self.assert_schedule([(0, 30), (5, 10), (15, 20)], False)
        self.assert_schedule([(5, 8), (9, 15)], True)

    def test_empty_single_and_touching(self) -> None:
        self.assert_schedule([], True)
        self.assert_schedule([(0, 1)], True)
        self.assert_schedule([(8, 10), (0, 8)], True)
        self.assert_schedule([(0, 1), (1, 2), (2, 3)], True)

    def test_overlapping_and_nested(self) -> None:
        self.assert_schedule([(1, 4), (3, 5)], False)
        self.assert_schedule([(1, 10), (2, 3), (4, 5)], False)
        self.assert_schedule([(1, 2), (1, 2)], False)
        self.assert_schedule([(1, 3), (1, 5)], False)

    def test_unsorted_and_boundaries(self) -> None:
        self.assert_schedule([(10, 20), (0, 5), (5, 10)], True)
        self.assert_schedule([(10, 20), (0, 5), (4, 11)], False)
        self.assert_schedule([(999999, 1000000), (0, 999999)], True)


if __name__ == "__main__":
    unittest.main()
