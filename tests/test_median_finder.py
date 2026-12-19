import unittest

from practice.median_finder import MedianFinder


class MedianFinderTests(unittest.TestCase):
    def test_finds_median_after_unsorted_insertions(self) -> None:
        finder = MedianFinder()
        for number in (1, 100, 2):
            finder.addNum(number)

        self.assertEqual(finder.findMedian(), 2.0)

    def test_finds_median_for_even_and_odd_counts(self) -> None:
        finder = MedianFinder()
        finder.addNum(1)
        finder.addNum(2)
        self.assertEqual(finder.findMedian(), 1.5)

        finder.addNum(3)
        self.assertEqual(finder.findMedian(), 2.0)

    def test_handles_duplicates_and_negative_numbers(self) -> None:
        finder = MedianFinder()
        for number in (-5, -1, -1, 3):
            finder.addNum(number)

        self.assertEqual(finder.findMedian(), -1.0)


if __name__ == "__main__":
    unittest.main()
