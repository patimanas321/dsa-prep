import unittest

from practice.unique_paths import Solution, SolutionRecursive


class UniquePathsTests(unittest.TestCase):
    def test_examples(self) -> None:
        solution = Solution()
        self.assertEqual(solution.uniquePaths(3, 7), 28)
        self.assertEqual(solution.uniquePaths(3, 2), 3)

    def test_single_row_or_column(self) -> None:
        solution = Solution()
        self.assertEqual(solution.uniquePaths(1, 1), 1)
        self.assertEqual(solution.uniquePaths(1, 100), 1)
        self.assertEqual(solution.uniquePaths(100, 1), 1)

    def test_rectangular_and_square_grids(self) -> None:
        solution = Solution()
        self.assertEqual(solution.uniquePaths(2, 5), 5)
        self.assertEqual(solution.uniquePaths(5, 2), 5)
        self.assertEqual(solution.uniquePaths(3, 3), 6)
        self.assertEqual(solution.uniquePaths(10, 10), 48620)

    def test_recursive_solution(self) -> None:
        solution = SolutionRecursive()
        self.assertEqual(solution.uniquePathsRecursive(1, 1), 1)
        self.assertEqual(solution.uniquePathsRecursive(2, 5), 5)
        self.assertEqual(solution.uniquePathsRecursive(3, 3), 6)


if __name__ == "__main__":
    unittest.main()
