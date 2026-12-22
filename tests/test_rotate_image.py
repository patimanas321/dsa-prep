import unittest

from practice.rotate_image import Solution


class RotateImageTests(unittest.TestCase):
    def assert_rotation(self, matrix: list[list[int]], expected: list[list[int]]) -> None:
        result = Solution().rotate(matrix)
        self.assertIsNone(result)
        self.assertEqual(matrix, expected)

    def test_examples(self) -> None:
        self.assert_rotation(
            [[1, 2, 3], [4, 5, 6], [7, 8, 9]],
            [[7, 4, 1], [8, 5, 2], [9, 6, 3]],
        )
        self.assert_rotation(
            [[5, 1, 9, 11], [2, 4, 8, 10], [13, 3, 6, 7], [15, 14, 12, 16]],
            [[15, 13, 2, 5], [14, 3, 4, 1], [12, 6, 8, 9], [16, 7, 10, 11]],
        )

    def test_small_matrices(self) -> None:
        self.assert_rotation([[7]], [[7]])
        self.assert_rotation([[1, 2], [3, 4]], [[3, 1], [4, 2]])

    def test_negative_and_duplicate_values(self) -> None:
        self.assert_rotation(
            [[-1, 0, -1], [2, 2, 2], [3, 4, 5]],
            [[3, 2, -1], [4, 2, 0], [5, 2, -1]],
        )

    def test_multiple_layers_with_center(self) -> None:
        self.assert_rotation(
            [[1, 2, 3, 4, 5], [6, 7, 8, 9, 10], [11, 12, 13, 14, 15],
             [16, 17, 18, 19, 20], [21, 22, 23, 24, 25]],
            [[21, 16, 11, 6, 1], [22, 17, 12, 7, 2], [23, 18, 13, 8, 3],
             [24, 19, 14, 9, 4], [25, 20, 15, 10, 5]],
        )

    def test_four_rotations_restore_original(self) -> None:
        matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
        for _ in range(4):
            Solution().rotate(matrix)
        self.assertEqual(matrix, [[1, 2, 3], [4, 5, 6], [7, 8, 9]])


if __name__ == "__main__":
    unittest.main()
