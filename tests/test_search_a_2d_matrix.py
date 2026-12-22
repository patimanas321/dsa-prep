import unittest

from practice.search_a_2d_matrix import Solution


class SearchA2DMatrixTests(unittest.TestCase):
    def test_examples(self) -> None:
        solution = Solution()
        matrix = [[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]]
        self.assertTrue(solution.searchMatrix(matrix, 3))
        self.assertFalse(solution.searchMatrix(matrix, 13))

    def test_single_cell(self) -> None:
        solution = Solution()
        self.assertTrue(solution.searchMatrix([[5]], 5))
        self.assertFalse(solution.searchMatrix([[5]], 4))

    def test_single_row_and_column(self) -> None:
        solution = Solution()
        self.assertTrue(solution.searchMatrix([[-3, 0, 4, 9]], 9))
        self.assertFalse(solution.searchMatrix([[-3, 0, 4, 9]], 2))
        self.assertTrue(solution.searchMatrix([[-3], [0], [4], [9]], -3))
        self.assertFalse(solution.searchMatrix([[-3], [0], [4], [9]], 2))

    def test_boundaries_and_gaps(self) -> None:
        solution = Solution()
        matrix = [[1, 3, 5], [10, 12, 14], [20, 22, 24]]
        self.assertTrue(solution.searchMatrix(matrix, 1))
        self.assertTrue(solution.searchMatrix(matrix, 10))
        self.assertTrue(solution.searchMatrix(matrix, 14))
        self.assertTrue(solution.searchMatrix(matrix, 24))
        self.assertFalse(solution.searchMatrix(matrix, 0))
        self.assertFalse(solution.searchMatrix(matrix, 7))
        self.assertFalse(solution.searchMatrix(matrix, 25))

    def test_duplicate_values_within_a_row(self) -> None:
        solution = Solution()
        matrix = [[1, 1, 3], [5, 7, 7]]
        self.assertTrue(solution.searchMatrix(matrix, 1))
        self.assertTrue(solution.searchMatrix(matrix, 7))
        self.assertFalse(solution.searchMatrix(matrix, 4))

if __name__ == "__main__":
    unittest.main()
