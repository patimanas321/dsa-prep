import unittest

from practice.minimum_window_substring import Solution, SolutionCountCheck


class MinimumWindowSubstringTests(unittest.TestCase):
    def assert_windows(self, s: str, t: str, expected: str) -> None:
        for solution_class in (SolutionCountCheck, Solution):
            with self.subTest(solution=solution_class.__name__, s=s, t=t):
                self.assertEqual(solution_class().minWindow(s, t), expected)

    def test_examples(self) -> None:
        self.assert_windows("ADOBECODEBANC", "ABC", "BANC")
        self.assert_windows("a", "a", "a")
        self.assert_windows("a", "aa", "")

    def test_repeated_characters(self) -> None:
        self.assert_windows("aa", "aa", "aa")
        self.assert_windows("bbaac", "aba", "baa")
        self.assert_windows("aabc", "abc", "abc")
        self.assert_windows("aaflslflsldkalskaaa", "aaa", "aaa")

    def test_missing_and_empty_inputs(self) -> None:
        self.assert_windows("abc", "d", "")
        self.assert_windows("", "a", "")
        self.assert_windows("abc", "", "")
        self.assert_windows("", "", "")

    def test_case_and_boundaries(self) -> None:
        self.assert_windows("aA", "A", "A")
        self.assert_windows("xyzabc", "abc", "abc")
        self.assert_windows("abcxyz", "abc", "abc")
        self.assert_windows("abc", "abc", "abc")


if __name__ == "__main__":
    unittest.main()
