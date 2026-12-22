import unittest

from practice.valid_palindrome_ii import Solution


class ValidPalindromeIITests(unittest.TestCase):
    def test_examples(self) -> None:
        solution = Solution()
        self.assertTrue(solution.validPalindrome("aba"))
        self.assertTrue(solution.validPalindrome("abca"))
        self.assertFalse(solution.validPalindrome("abc"))

    def test_short_and_already_palindromic_strings(self) -> None:
        solution = Solution()
        self.assertTrue(solution.validPalindrome("a"))
        self.assertTrue(solution.validPalindrome("ab"))
        self.assertTrue(solution.validPalindrome("abba"))
        self.assertTrue(solution.validPalindrome("aaaaa"))

    def test_delete_from_either_side(self) -> None:
        solution = Solution()
        self.assertTrue(solution.validPalindrome("abecba"))
        self.assertTrue(solution.validPalindrome("abceba"))
        self.assertTrue(solution.validPalindrome("deeee"))
        self.assertTrue(solution.validPalindrome("eeeed"))

    def test_more_than_one_deletion_needed(self) -> None:
        solution = Solution()
        self.assertFalse(solution.validPalindrome("abcdef"))
        self.assertFalse(solution.validPalindrome("abcda"))
        self.assertFalse(solution.validPalindrome("aabb"))

    def test_long_inputs(self) -> None:
        solution = Solution()
        self.assertTrue(solution.validPalindrome("a" * 50000 + "b" + "a" * 49999))
        self.assertFalse(solution.validPalindrome("a" * 99998 + "bc"))


if __name__ == "__main__":
    unittest.main()
