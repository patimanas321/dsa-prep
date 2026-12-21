import unittest

from practice.minimum_path_sum import Solution


class MinimumPathSumTests(unittest.TestCase):
    def test_examples(self) -> None:
        solution = Solution()
        self.assertEqual(solution.minPathSum([[1, 3, 1], [1, 5, 1], [4, 2, 1]]), 7)
        self.assertEqual(solution.minPathSum([[1, 2, 3], [4, 5, 6]]), 12)

    def test_single_cell_row_and_column(self) -> None:
        solution = Solution()
        self.assertEqual(solution.minPathSum([[5]]), 5)
        self.assertEqual(solution.minPathSum([[1, 2, 3]]), 6)
        self.assertEqual(solution.minPathSum([[1], [2], [3]]), 6)

    def test_zeros_and_competing_paths(self) -> None:
        solution = Solution()
        self.assertEqual(solution.minPathSum([[0, 0], [0, 0]]), 0)
        self.assertEqual(solution.minPathSum([[1, 100, 1], [1, 100, 1], [1, 1, 1]]), 5)


if __name__ == "__main__":
    unittest.main()
