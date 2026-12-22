import unittest

from practice.non_overlapping_intervals import Solution


class NonOverlappingIntervalsTests(unittest.TestCase):
    def test_examples(self) -> None:
        solution = Solution()
        self.assertEqual(solution.eraseOverlapIntervals([[1, 2], [2, 3], [3, 4], [1, 3]]), 1)
        self.assertEqual(solution.eraseOverlapIntervals([[1, 2], [1, 2], [1, 2]]), 2)
        self.assertEqual(solution.eraseOverlapIntervals([[1, 2], [2, 3]]), 0)

    def test_single_and_disjoint(self) -> None:
        solution = Solution()
        self.assertEqual(solution.eraseOverlapIntervals([[1, 2]]), 0)
        self.assertEqual(solution.eraseOverlapIntervals([[8, 9], [1, 2], [4, 5]]), 0)
        self.assertEqual(solution.eraseOverlapIntervals([[-3, -2], [-2, -1], [-1, 0]]), 0)

    def test_nested_and_overlapping(self) -> None:
        solution = Solution()
        self.assertEqual(solution.eraseOverlapIntervals([[1, 10], [2, 3], [4, 5], [6, 7]]), 1)
        self.assertEqual(solution.eraseOverlapIntervals([[1, 5], [2, 6], [3, 7]]), 2)
        self.assertEqual(solution.eraseOverlapIntervals([[1, 4], [1, 2], [2, 3], [3, 4]]), 1)
        self.assertEqual(solution.eraseOverlapIntervals([[1, 3], [2, 3], [3, 4]]), 1)

    def test_negative_and_boundary_values(self) -> None:
        solution = Solution()
        self.assertEqual(solution.eraseOverlapIntervals([[-5, -2], [-4, -3], [-3, 0]]), 1)
        self.assertEqual(solution.eraseOverlapIntervals([[-50000, 50000], [-1, 0], [0, 1]]), 1)


if __name__ == "__main__":
    unittest.main()
