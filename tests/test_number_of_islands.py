import unittest

from practice.number_of_islands import Solution


class NumberOfIslandsTests(unittest.TestCase):
    def test_example_grid_has_three_islands(self) -> None:
        grid = [
            ["1", "1", "0", "0", "0"],
            ["1", "1", "0", "0", "0"],
            ["0", "0", "1", "0", "0"],
            ["0", "0", "0", "1", "1"],
        ]

        self.assertEqual(Solution().numIslands(grid), 3)

    def test_water_cells_are_not_counted_as_islands(self) -> None:
        self.assertEqual(Solution().numIslands([["0", "0"], ["0", "0"]]), 0)

    def test_diagonal_land_cells_are_separate_islands(self) -> None:
        self.assertEqual(Solution().numIslands([["1", "0"], ["0", "1"]]), 2)

if __name__ == "__main__":
    unittest.main()
