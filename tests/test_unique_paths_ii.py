import unittest

from practice.unique_paths_ii import Solution


class UniquePathsIITests(unittest.TestCase):
    def test_examples(self) -> None:
        solution = Solution()
        self.assertEqual(
            solution.uniquePathsWithObstacles([[0, 0, 0], [0, 1, 0], [0, 0, 0]]),
            2,
        )
        self.assertEqual(solution.uniquePathsWithObstacles([[0, 1], [0, 0]]), 1)

    def test_single_cell_and_blocked_endpoints(self) -> None:
        solution = Solution()
        self.assertEqual(solution.uniquePathsWithObstacles([[0]]), 1)
        self.assertEqual(solution.uniquePathsWithObstacles([[1]]), 0)
        self.assertEqual(solution.uniquePathsWithObstacles([[1, 0], [0, 0]]), 0)
        self.assertEqual(solution.uniquePathsWithObstacles([[0, 0], [0, 1]]), 0)

    def test_single_row_and_column(self) -> None:
        solution = Solution()
        self.assertEqual(solution.uniquePathsWithObstacles([[0, 0, 0]]), 1)
        self.assertEqual(solution.uniquePathsWithObstacles([[0, 1, 0]]), 0)
        self.assertEqual(solution.uniquePathsWithObstacles([[0], [1], [0]]), 0)

    def test_obstacle_barrier(self) -> None:
        grid = [[0, 0, 0], [1, 1, 1], [0, 0, 0]]
        self.assertEqual(Solution().uniquePathsWithObstacles(grid), 0)


if __name__ == "__main__":
    unittest.main()
