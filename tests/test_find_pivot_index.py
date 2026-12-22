import unittest

from practice.find_pivot_index import Solution, SolutionOptimal


class FindPivotIndexTests(unittest.TestCase):
    def test_examples(self) -> None:
        solution = Solution()
        self.assertEqual(solution.pivotIndex([1, 7, 3, 6, 5, 6]), 3)
        self.assertEqual(solution.pivotIndex([1, 2, 3]), -1)
        self.assertEqual(solution.pivotIndex([2, 1, -1]), 0)

    def test_edges_and_single_element(self) -> None:
        solution = Solution()
        self.assertEqual(solution.pivotIndex([7]), 0)
        self.assertEqual(solution.pivotIndex([1, -1, 0]), 2)

    def test_negatives_and_multiple_pivots(self) -> None:
        solution = Solution()
        self.assertEqual(solution.pivotIndex([-1, -1, 0, -1, -1]), 2)
        self.assertEqual(solution.pivotIndex([0, 0, 0]), 0)
        self.assertEqual(solution.pivotIndex([1, -1, 1, -1, 1]), 0)

    def test_optimal_solution(self) -> None:
        cases = (
            ([1, 7, 3, 6, 5, 6], 3),
            ([1, 2, 3], -1),
            ([2, 1, -1], 0),
            ([7], 0),
            ([1, -1, 0], 2),
            ([-1, -1, 0, -1, -1], 2),
            ([0, 0, 0], 0),
            ([1, -1, 1, -1, 1], 0),
        )
        for nums, expected in cases:
            with self.subTest(nums=nums):
                self.assertEqual(SolutionOptimal().pivotIndex(nums), expected)


if __name__ == "__main__":
    unittest.main()
