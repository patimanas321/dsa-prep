import unittest

from practice.climbing_stairs import Solution, SolutionOptimal, SolutionRecursive


class ClimbingStairsTests(unittest.TestCase):
    def test_base_case_and_examples(self) -> None:
        solution = Solution()
        self.assertEqual(solution.climbStairs(0), 1)
        self.assertEqual(solution.climbStairs(1), 1)
        self.assertEqual(solution.climbStairs(2), 2)
        self.assertEqual(solution.climbStairs(3), 3)
        self.assertEqual(solution.climbStairs(5), 8)

    def test_optimized(self) -> None:
        solution = SolutionOptimal()
        for n, expected in ((0, 1), (1, 1), (2, 2), (5, 8), (45, 1836311903)):
            with self.subTest(n=n):
                self.assertEqual(solution.climbStairs(n), expected)

    def test_recursive(self) -> None:
        for n, expected in ((0, 1), (1, 1), (2, 2), (5, 8)):
            with self.subTest(n=n):
                self.assertEqual(SolutionRecursive().climbStairs(n), expected)


if __name__ == "__main__":
    unittest.main()
