import unittest

from practice.valid_palindrome import Solution


class ValidPalindromeTests(unittest.TestCase):
    def test_examples(self) -> None:
        solution = Solution()
        self.assertTrue(solution.isPalindrome("A man, a plan, a canal: Panama"))
        self.assertFalse(solution.isPalindrome("race a car"))
        self.assertTrue(solution.isPalindrome(" "))

    def test_case_and_punctuation(self) -> None:
        solution = Solution()
        self.assertTrue(solution.isPalindrome(".,!"))
        self.assertTrue(solution.isPalindrome(".,A!"))
        self.assertTrue(solution.isPalindrome("No 'x' in Nixon"))
        self.assertFalse(solution.isPalindrome("a.,b"))

    def test_digits_are_significant(self) -> None:
        solution = Solution()
        self.assertTrue(solution.isPalindrome("1a2A1"))
        self.assertFalse(solution.isPalindrome("0P"))
        self.assertFalse(solution.isPalindrome("a1"))

    def test_long_input(self) -> None:
        solution = Solution()
        self.assertTrue(solution.isPalindrome("A" * 99999 + "!" + "a" * 99999))
        self.assertFalse(solution.isPalindrome("a" * 99999 + "b"))


if __name__ == "__main__":
    unittest.main()
