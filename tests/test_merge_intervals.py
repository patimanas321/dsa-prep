import unittest

from practice.merge_intervals import Solution


class MergeIntervalsTests(unittest.TestCase):
    def assert_merge(self, intervals: list[list[int]], expected: list[list[int]]) -> None:
        result = Solution().merge(intervals)
        self.assertIsInstance(result, list)
        self.assertEqual(sorted(result), sorted(expected))

    def test_examples(self) -> None:
        self.assert_merge(
            [[1, 3], [2, 6], [8, 10], [15, 18]],
            [[1, 6], [8, 10], [15, 18]],
        )
        self.assert_merge([[1, 4], [4, 5]], [[1, 5]])
        self.assert_merge([[4, 7], [1, 4]], [[1, 7]])

    def test_single_and_disjoint_intervals(self) -> None:
        self.assert_merge([[1, 4]], [[1, 4]])
        self.assert_merge([[8, 9], [1, 2], [4, 5]], [[1, 2], [4, 5], [8, 9]])
        self.assert_merge([[1, 2], [3, 4]], [[1, 2], [3, 4]])

    def test_nested_and_duplicate_intervals(self) -> None:
        self.assert_merge([[1, 10], [2, 3], [4, 8]], [[1, 10]])
        self.assert_merge([[1, 4], [1, 2], [1, 4]], [[1, 4]])
        self.assert_merge([[2, 5], [1, 5]], [[1, 5]])

    def test_chain_and_point_intervals(self) -> None:
        self.assert_merge([[5, 7], [1, 3], [3, 5]], [[1, 7]])
        self.assert_merge([[0, 0], [0, 1], [2, 2]], [[0, 1], [2, 2]])
        self.assert_merge([[10000, 10000], [0, 0]], [[0, 0], [10000, 10000]])


if __name__ == "__main__":
    unittest.main()
