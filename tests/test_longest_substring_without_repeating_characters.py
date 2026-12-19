import unittest

from practice.longest_substring_without_repeating_characters import Solution


class LongestSubstringTests(unittest.TestCase):
    def test_examples(self) -> None:
        solution = Solution()

        self.assertEqual(solution.lengthOfLongestSubstring("abcabcbb"), 3)
        self.assertEqual(solution.lengthOfLongestSubstring("bbbbb"), 1)
        self.assertEqual(solution.lengthOfLongestSubstring("pwwkew"), 3)

    def test_empty_and_single_character_strings(self) -> None:
        solution = Solution()

        self.assertEqual(solution.lengthOfLongestSubstring(""), 0)
        self.assertEqual(solution.lengthOfLongestSubstring("a"), 1)

    def test_all_unique_and_all_repeated_characters(self) -> None:
        solution = Solution()

        self.assertEqual(solution.lengthOfLongestSubstring("abcdef"), 6)
        self.assertEqual(solution.lengthOfLongestSubstring("aaaaaa"), 1)

    def test_repeats_within_the_current_window(self) -> None:
        solution = Solution()

        self.assertEqual(solution.lengthOfLongestSubstring("abba"), 2)
        self.assertEqual(solution.lengthOfLongestSubstring("tmmzuxt"), 5)

    def test_spaces_symbols_and_case_are_characters(self) -> None:
        solution = Solution()

        self.assertEqual(solution.lengthOfLongestSubstring("a b!a"), 4)
        self.assertEqual(solution.lengthOfLongestSubstring("Aa"), 2)


if __name__ == "__main__":
    unittest.main()
