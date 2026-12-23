import unittest

from practice.flood_fill import Solution


class FloodFillTests(unittest.TestCase):
    def test_examples(self) -> None:
        solution = Solution()
        image = [[1, 1, 1], [1, 1, 0], [1, 0, 1]]
        result = solution.floodFill(image, 1, 1, 2)
        self.assertIs(result, image)
        self.assertEqual(image, [[2, 2, 2], [2, 2, 0], [2, 0, 1]])
        self.assertEqual(solution.floodFill([[0, 0, 0], [0, 0, 0]], 0, 0, 0), [[0, 0, 0], [0, 0, 0]])

    def test_single_pixel_and_one_row(self) -> None:
        solution = Solution()
        self.assertEqual(solution.floodFill([[1]], 0, 0, 0), [[0]])
        self.assertEqual(solution.floodFill([[1, 1, 0, 1]], 0, 1, 3), [[3, 3, 0, 1]])

    def test_diagonal_and_disconnected_pixels(self) -> None:
        image = [[1, 0, 1], [0, 1, 0], [1, 0, 1]]
        self.assertEqual(Solution().floodFill(image, 0, 0, 2), [[2, 0, 1], [0, 1, 0], [1, 0, 1]])

    def test_fill_connected_region_from_edge(self) -> None:
        image = [[2, 2, 1], [2, 1, 1], [2, 2, 2]]
        self.assertEqual(Solution().floodFill(image, 2, 2, 4), [[4, 4, 1], [4, 1, 1], [4, 4, 4]])


if __name__ == "__main__":
    unittest.main()
