import unittest

from practice.search_in_rotated_sorted_array import Solution


class SearchInRotatedSortedArrayTests(unittest.TestCase):
    def test_finds_target_in_rotated_array(self) -> None:
        nums = [4, 5, 6, 7, 0, 1, 2]

        self.assertEqual(Solution().search(nums, 0), 4)
        self.assertEqual(Solution().search(nums, 6), 2)

    def test_returns_negative_one_when_target_is_missing(self) -> None:
        self.assertEqual(Solution().search([4, 5, 6, 7, 0, 1, 2], 3), -1)

    def test_handles_unrotated_and_single_element_arrays(self) -> None:
        self.assertEqual(Solution().search([1, 2, 3, 4, 5], 4), 3)
        self.assertEqual(Solution().search([1], 1), 0)
        self.assertEqual(Solution().search([1], 0), -1)

    def test_handles_empty_array(self) -> None:
        self.assertEqual(Solution().search([], 5), -1)


if __name__ == "__main__":
    unittest.main()
