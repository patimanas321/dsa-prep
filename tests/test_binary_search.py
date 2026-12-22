import unittest

from practice.binary_search import Solution


class BinarySearchTests(unittest.TestCase):
    def test_examples(self) -> None:
        solution = Solution()
        self.assertEqual(solution.search([-1, 0, 3, 5, 9, 12], 9), 4)
        self.assertEqual(solution.search([-1, 0, 3, 5, 9, 12], 2), -1)

    def test_single_and_two_elements(self) -> None:
        solution = Solution()
        self.assertEqual(solution.search([5], 5), 0)
        self.assertEqual(solution.search([5], 3), -1)
        self.assertEqual(solution.search([2, 8], 2), 0)
        self.assertEqual(solution.search([2, 8], 8), 1)
        self.assertEqual(solution.search([2, 8], 5), -1)

    def test_first_middle_and_last(self) -> None:
        solution = Solution()
        nums = [-9, -4, 0, 3, 8, 12, 20]
        self.assertEqual(solution.search(nums, -9), 0)
        self.assertEqual(solution.search(nums, 3), 3)
        self.assertEqual(solution.search(nums, 20), 6)

    def test_absent_targets(self) -> None:
        solution = Solution()
        nums = [-8, -3, 2, 6]
        self.assertEqual(solution.search(nums, -9), -1)
        self.assertEqual(solution.search(nums, -1), -1)
        self.assertEqual(solution.search(nums, 7), -1)


if __name__ == "__main__":
    unittest.main()
