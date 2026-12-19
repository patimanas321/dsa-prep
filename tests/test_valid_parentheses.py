import unittest

from practice.valid_parentheses import Solution


class ValidParenthesesTests(unittest.TestCase):
    def test_accepts_empty_and_balanced_strings(self) -> None:
        solution = Solution()

        self.assertTrue(solution.isValid(""))
        self.assertTrue(solution.isValid("()"))
        self.assertTrue(solution.isValid("()[]{}"))
        self.assertTrue(solution.isValid("{[]}"))

    def test_rejects_mismatched_or_misordered_brackets(self) -> None:
        solution = Solution()

        self.assertFalse(solution.isValid("(]"))
        self.assertFalse(solution.isValid("([)]"))

    def test_rejects_unmatched_opening_or_closing_brackets(self) -> None:
        solution = Solution()

        self.assertFalse(solution.isValid("("))
        self.assertFalse(solution.isValid("]"))
        self.assertFalse(solution.isValid("()("))


if __name__ == "__main__":
    unittest.main()
