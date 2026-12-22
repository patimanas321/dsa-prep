import unittest

from practice.is_subsequence import Solution


class IsSubsequenceTests(unittest.TestCase):
    def test_examples(self) -> None:
        solution = Solution()
        self.assertTrue(solution.isSubsequence("abc", "ahbgdc"))
        self.assertFalse(solution.isSubsequence("axc", "ahbgdc"))

    def test_empty_and_single_character(self) -> None:
        solution = Solution()
        self.assertTrue(solution.isSubsequence("", ""))
        self.assertTrue(solution.isSubsequence("", "abc"))
        self.assertFalse(solution.isSubsequence("a", ""))
        self.assertTrue(solution.isSubsequence("a", "a"))
        self.assertFalse(solution.isSubsequence("a", "b"))

    def test_order_and_repeated_characters(self) -> None:
        solution = Solution()
        self.assertTrue(solution.isSubsequence("abc", "abc"))
        self.assertTrue(solution.isSubsequence("aaa", "abacada"))
        self.assertFalse(solution.isSubsequence("aaaa", "abaca"))
        self.assertFalse(solution.isSubsequence("acb", "abc"))
        self.assertFalse(solution.isSubsequence("abc", "ab"))

    def test_long_target(self) -> None:
        solution = Solution()
        self.assertTrue(solution.isSubsequence("a" * 100, "b" * 9900 + "a" * 100))
        self.assertFalse(solution.isSubsequence("a" * 99 + "b", "a" * 10000))


if __name__ == "__main__":
    unittest.main()
