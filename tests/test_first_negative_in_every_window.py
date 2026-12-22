import unittest

from practice.first_negative_in_every_window import Solution


class FirstNegativeInEveryWindowTests(unittest.TestCase):
    def test_examples(self) -> None:
        solution = Solution()
        self.assertEqual(
            solution.firstNegInt([12, -1, -7, 8, -15, 30, 16, 28], 3),
            [-1, -1, -7, -15, -15, 0],
        )
        self.assertEqual(solution.firstNegInt([12, 1, 3, 5], 3), [0, 0])

    def test_window_boundaries(self) -> None:
        solution = Solution()
        self.assertEqual(solution.firstNegInt([-2], 1), [-2])
        self.assertEqual(solution.firstNegInt([0, -2, 3], 1), [0, -2, 0])
        self.assertEqual(solution.firstNegInt([0, -2, -3], 3), [-2])
        self.assertEqual(solution.firstNegInt([0, 2, 3], 3), [0])

    def test_expiring_and_repeated_negatives(self) -> None:
        solution = Solution()
        self.assertEqual(solution.firstNegInt([-2, -2, 0, -3], 2), [-2, -2, -3])
        self.assertEqual(solution.firstNegInt([-1, 2, 3, -4], 2), [-1, 0, -4])
        self.assertEqual(solution.firstNegInt([-3, -2, -1], 2), [-3, -2])


if __name__ == "__main__":
    unittest.main()
