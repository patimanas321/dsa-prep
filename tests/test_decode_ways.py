import unittest

from practice.decode_ways import Solution, SolutionOptimal, SolutionRecursive


class DecodeWaysTests(unittest.TestCase):
    def test_range_check_validity(self) -> None:
        solution = Solution()
        for value in ("1", "9", "10", "20", "26"):
            with self.subTest(value=value):
                self.assertTrue(solution.isValid(value))
        for value in ("", "0", "06", "27", "100", "a", "1a", "2/"):
            with self.subTest(value=value):
                self.assertFalse(solution.isValid(value))

    def test_decodings(self) -> None:
        solution = Solution()
        cases = (
            ("", 1),
            ("12", 2),
            ("226", 3),
            ("06", 0),
            ("10", 1),
            ("20", 1),
            ("30", 0),
            ("100", 0),
            ("101", 1),
            ("2101", 1),
            ("11106", 2),
            ("27", 1),
        )
        for s, expected in cases:
            with self.subTest(s=s):
                self.assertEqual(solution.numDecodings(s), expected)
                self.assertEqual(SolutionOptimal().numDecodings(s), expected)
                self.assertEqual(SolutionRecursive().numDecodings(s), expected)


if __name__ == "__main__":
    unittest.main()
