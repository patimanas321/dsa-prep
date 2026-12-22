import unittest

from practice.trapping_rain_water import Solution, SolutionPrefixSuffix


class TrappingRainWaterTests(unittest.TestCase):
    def test_example_one(self) -> None:
        heights = [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]

        self.assertEqual(Solution().trap(heights), 6)

    def test_example_two(self) -> None:
        self.assertEqual(Solution().trap([4, 2, 0, 3, 2, 5]), 9)

    def test_empty_and_single_bar_inputs(self) -> None:
        self.assertEqual(Solution().trap([]), 0)
        self.assertEqual(Solution().trap([0]), 0)

    def test_monotonic_and_flat_elevations_trap_no_water(self) -> None:
        self.assertEqual(Solution().trap([1, 2, 3]), 0)
        self.assertEqual(Solution().trap([3, 2, 1]), 0)
        self.assertEqual(Solution().trap([2, 2, 2]), 0)

    def test_prefix_suffix_solution(self) -> None:
        cases = (
            ([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1], 6),
            ([4, 2, 0, 3, 2, 5], 9),
            ([], 0),
            ([0], 0),
            ([1, 2, 3], 0),
            ([3, 2, 1], 0),
            ([2, 2, 2], 0),
            ([3, 0, 1, 3, 0, 5], 8),
        )
        for heights, expected in cases:
            with self.subTest(heights=heights):
                self.assertEqual(SolutionPrefixSuffix().trap(heights), expected)


if __name__ == "__main__":
    unittest.main()
