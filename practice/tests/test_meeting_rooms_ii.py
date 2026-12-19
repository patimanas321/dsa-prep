import unittest

from practice.meeting_rooms_ii import Solution


class MeetingRoomsIITests(unittest.TestCase):
    def test_examples(self) -> None:
        solution = Solution()
        self.assertEqual(
            solution.minMeetingRooms([[0, 30], [5, 10], [15, 20]]), 2
        )
        self.assertEqual(solution.minMeetingRooms([[7, 10], [2, 4]]), 1)

    def test_meetings_touching_at_an_endpoint_do_not_overlap(self) -> None:
        self.assertEqual(
            Solution().minMeetingRooms([[0, 8], [8, 10]]), 1
        )

    def test_empty_schedule(self) -> None:
        self.assertEqual(Solution().minMeetingRooms([]), 0)


if __name__ == "__main__":
    unittest.main()
