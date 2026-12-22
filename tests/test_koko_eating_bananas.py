import unittest

from practice.koko_eating_bananas import Solution, SolutionBruteForce


class KokoEatingBananasTests(unittest.TestCase):
    def test_examples(self) -> None:
        solution = Solution()
        self.assertEqual(solution.minEatingSpeed([3, 6, 7, 11], 8), 4)
        self.assertEqual(solution.minEatingSpeed([30, 11, 23, 4, 20], 5), 30)
        self.assertEqual(solution.minEatingSpeed([30, 11, 23, 4, 20], 6), 23)

    def test_single_pile_and_slow_speed(self) -> None:
        solution = Solution()
        self.assertEqual(solution.minEatingSpeed([10], 3), 4)
        self.assertEqual(solution.minEatingSpeed([10], 10), 1)
        self.assertEqual(solution.minEatingSpeed([1, 1, 1], 3), 1)

    def test_pile_boundaries_and_rounding(self) -> None:
        solution = Solution()
        self.assertEqual(solution.minEatingSpeed([9, 8, 7], 3), 9)
        self.assertEqual(solution.minEatingSpeed([5, 5, 5], 6), 3)
        self.assertEqual(solution.minEatingSpeed([1, 4, 3, 2], 9), 2)

    def test_large_values(self) -> None:
        solution = Solution()
        self.assertEqual(solution.minEatingSpeed([1_000_000_000], 1_000_000_000), 1)
        self.assertEqual(solution.minEatingSpeed([1_000_000_000, 1_000_000_000], 3), 1_000_000_000)
        self.assertEqual(solution.minEatingSpeed([312_884_470], 312_884_469), 2)

    def test_brute_force(self) -> None:
        cases = (
            ([3, 6, 7, 11], 8, 4),
            ([30, 11, 23, 4, 20], 5, 30),
            ([30, 11, 23, 4, 20], 6, 23),
            ([10], 3, 4),
            ([1, 1, 1], 3, 1),
            ([5, 5, 5], 6, 3),
        )
        for piles, h, expected in cases:
            with self.subTest(piles=piles, h=h):
                self.assertEqual(SolutionBruteForce().minEatingSpeed(piles, h), expected)


if __name__ == "__main__":
    unittest.main()
