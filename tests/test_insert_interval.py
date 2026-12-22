import unittest

from practice.insert_interval import Solution


class InsertIntervalTests(unittest.TestCase):
    def test_examples(self) -> None:
        solution = Solution()
        self.assertEqual(solution.insert([[1, 3], [6, 9]], [2, 5]), [[1, 5], [6, 9]])
        self.assertEqual(
            solution.insert([[1, 2], [3, 5], [6, 7], [8, 10], [12, 16]], [4, 8]),
            [[1, 2], [3, 10], [12, 16]],
        )

    def test_empty_and_disjoint_insertions(self) -> None:
        solution = Solution()
        self.assertEqual(solution.insert([], [5, 7]), [[5, 7]])
        self.assertEqual(solution.insert([[3, 5]], [0, 1]), [[0, 1], [3, 5]])
        self.assertEqual(solution.insert([[1, 2], [6, 7]], [3, 5]), [[1, 2], [3, 5], [6, 7]])
        self.assertEqual(solution.insert([[1, 2]], [3, 4]), [[1, 2], [3, 4]])

    def test_containment_and_full_overlap(self) -> None:
        solution = Solution()
        self.assertEqual(solution.insert([[1, 10]], [3, 5]), [[1, 10]])
        self.assertEqual(solution.insert([[1, 2], [4, 5]], [0, 6]), [[0, 6]])
        self.assertEqual(solution.insert([[1, 4]], [1, 4]), [[1, 4]])

    def test_touching_endpoints_and_points(self) -> None:
        solution = Solution()
        self.assertEqual(solution.insert([[1, 2], [5, 7]], [2, 5]), [[1, 7]])
        self.assertEqual(solution.insert([[0, 0], [2, 2]], [0, 2]), [[0, 2]])
        self.assertEqual(solution.insert([[0, 2], [5, 8]], [3, 3]), [[0, 2], [3, 3], [5, 8]])
        self.assertEqual(solution.insert([[0, 0]], [100000, 100000]), [[0, 0], [100000, 100000]])


if __name__ == "__main__":
    unittest.main()
