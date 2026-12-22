import unittest

from practice.find_peak_element import Solution


class FindPeakElementTests(unittest.TestCase):
    def assert_peak(self, nums: list[int]) -> None:
        index = Solution().findPeakElement(nums)
        self.assertTrue(0 <= index < len(nums), f"Invalid peak index: {index}")
        if index > 0:
            self.assertGreater(nums[index], nums[index - 1])
        if index < len(nums) - 1:
            self.assertGreater(nums[index], nums[index + 1])

    def test_examples(self) -> None:
        self.assertEqual(Solution().findPeakElement([1, 2, 3, 1]), 2)
        self.assertIn(Solution().findPeakElement([1, 2, 1, 3, 5, 6, 4]), [1, 5])

    def test_single_and_two_elements(self) -> None:
        self.assertEqual(Solution().findPeakElement([5]), 0)
        self.assertEqual(Solution().findPeakElement([1, 2]), 1)
        self.assertEqual(Solution().findPeakElement([2, 1]), 0)

    def test_monotonic_and_negative_values(self) -> None:
        self.assertEqual(Solution().findPeakElement([-5, -2, 0, 3]), 3)
        self.assertEqual(Solution().findPeakElement([3, 0, -2, -5]), 0)
        self.assert_peak([-10, -2, -8])

    def test_multiple_peaks(self) -> None:
        self.assert_peak([4, 1, 3, 0, 5, 2])
        self.assert_peak([1, 5, 2, 4, 3, 6])


if __name__ == "__main__":
    unittest.main()
