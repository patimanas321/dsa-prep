import unittest

from practice.find_minimum_in_rotated_sorted_array import Solution


class FindMinimumInRotatedSortedArrayTests(unittest.TestCase):
    def test_examples(self) -> None:
        solution = Solution()
        self.assertEqual(solution.findMin([3, 4, 5, 1, 2]), 1)
        self.assertEqual(solution.findMin([4, 5, 6, 7, 0, 1, 2]), 0)
        self.assertEqual(solution.findMin([11, 13, 15, 17]), 11)

    def test_single_and_two_elements(self) -> None:
        solution = Solution()
        self.assertEqual(solution.findMin([-5]), -5)
        self.assertEqual(solution.findMin([1, 2]), 1)
        self.assertEqual(solution.findMin([2, 1]), 1)

    def test_each_rotation(self) -> None:
        solution = Solution()
        nums = [-10, -3, 0, 4, 9, 20]
        for split in range(len(nums)):
            rotated = nums[split:] + nums[:split]
            with self.subTest(rotated=rotated):
                self.assertEqual(solution.findMin(rotated), -10)

    def test_boundary_values(self) -> None:
        solution = Solution()
        self.assertEqual(solution.findMin([4999, 5000, -5000, -4999]), -5000)
        self.assertEqual(solution.findMin([5, 6, 7, 1]), 1)


if __name__ == "__main__":
    unittest.main()
