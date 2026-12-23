import unittest

from practice.palindromic_substrings import Solution


class PalindromicSubstringsTests(unittest.TestCase):
    def test_examples(self) -> None:
        solution = Solution()
        self.assertEqual(solution.countSubstrings("abc"), 3)
        self.assertEqual(solution.countSubstrings("aaa"), 6)

    def test_single_and_two_characters(self) -> None:
        solution = Solution()
        self.assertEqual(solution.countSubstrings("a"), 1)
        self.assertEqual(solution.countSubstrings("aa"), 3)
        self.assertEqual(solution.countSubstrings("ab"), 2)

    def test_odd_even_and_overlapping_palindromes(self) -> None:
        solution = Solution()
        self.assertEqual(solution.countSubstrings("abba"), 6)
        self.assertEqual(solution.countSubstrings("ababa"), 9)
        self.assertEqual(solution.countSubstrings("racecar"), 10)
        self.assertEqual(solution.countSubstrings("aaaa"), 10)

    def test_maximum_repeated_input(self) -> None:
        self.assertEqual(Solution().countSubstrings("a" * 1000), 500500)


if __name__ == "__main__":
    unittest.main()
