import unittest

from practice.house_robber_ii import Solution


class HouseRobberIITests(unittest.TestCase):
    def test_examples(self) -> None:
        solution = Solution()
        self.assertEqual(solution.rob([2, 3, 2]), 3)
        self.assertEqual(solution.rob([1, 2, 3, 1]), 4)
        self.assertEqual(solution.rob([1, 2, 3]), 3)

    def test_empty_and_small_inputs(self) -> None:
        solution = Solution()
        self.assertEqual(solution.rob([]), 0)
        self.assertEqual(solution.rob([5]), 5)
        self.assertEqual(solution.rob([2, 7]), 7)
        self.assertEqual(solution.rob([0, 0, 0]), 0)

    def test_first_and_last_are_adjacent(self) -> None:
        self.assertEqual(Solution().rob([5, 1, 1, 5]), 6)

    def test_best_choice_can_include_either_end(self) -> None:
        solution = Solution()
        self.assertEqual(solution.rob([10, 1, 1, 1]), 11)
        self.assertEqual(solution.rob([1, 1, 1, 10]), 11)


if __name__ == "__main__":
    unittest.main()
