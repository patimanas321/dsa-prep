import unittest

from practice.longest_k_unique_characters_substring import Solution


class LongestKUniqueCharactersSubstringTests(unittest.TestCase):
    def test_examples(self) -> None:
        solution = Solution()
        self.assertEqual(solution.longestKSubstr("aabacbebebe", 3), 7)
        self.assertEqual(solution.longestKSubstr("aaaa", 2), -1)
        self.assertEqual(solution.longestKSubstr("aabaaab", 2), 7)

    def test_single_and_all_unique(self) -> None:
        solution = Solution()
        self.assertEqual(solution.longestKSubstr("a", 1), 1)
        self.assertEqual(solution.longestKSubstr("aaaa", 1), 4)
        self.assertEqual(solution.longestKSubstr("abcdef", 3), 3)
        self.assertEqual(solution.longestKSubstr("abcdef", 6), 6)

    def test_exactly_k_and_window_shrinking(self) -> None:
        solution = Solution()
        self.assertEqual(solution.longestKSubstr("abaccc", 2), 4)
        self.assertEqual(solution.longestKSubstr("abcbbbbcccbdddadacb", 2), 10)
        self.assertEqual(solution.longestKSubstr("abac", 3), 4)
        self.assertEqual(solution.longestKSubstr("abac", 4), -1)

    def test_zero_and_large_input(self) -> None:
        solution = Solution()
        self.assertEqual(solution.longestKSubstr("abc", 0), -1)
        self.assertEqual(solution.longestKSubstr("a" * 50000 + "b" * 50000, 2), 100000)


if __name__ == "__main__":
    unittest.main()
