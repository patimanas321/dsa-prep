import unittest

from practice.house_robber import Solution


class HouseRobberTests(unittest.TestCase):
    def test_empty_input(self) -> None:
        self.assertEqual(Solution().rob([]), 0)

    def test_examples(self) -> None:
        solution = Solution()
        self.assertEqual(solution.rob([1, 2, 3, 1]), 4)
        self.assertEqual(solution.rob([2, 7, 9, 3, 1]), 12)

    def test_single_and_adjacent_houses(self) -> None:
        solution = Solution()
        self.assertEqual(solution.rob([5]), 5)
        self.assertEqual(solution.rob([2, 7]), 7)

    def test_best_choice_can_include_both_ends(self) -> None:
        self.assertEqual(Solution().rob([2, 1, 1, 2]), 4)

    def test_zero_values(self) -> None:
        self.assertEqual(Solution().rob([0, 0, 0]), 0)

    def test_negative_values(self) -> None:
        self.assertEqual(Solution().rob([-1, -2, -3, -4]), 0)
        self.assertEqual(Solution().rob([-2, -1]), 0)

    def test_mixed_values(self) -> None:
        solution = Solution()
        self.assertEqual(solution.rob([5, -1, 4, 2, 3]), 12)
        self.assertEqual(solution.rob([3, 2, 1, 4]), 7)


if __name__ == "__main__":
    unittest.main()
