import unittest

from practice.longest_repeating_character_replacement import Solution


class LongestRepeatingCharacterReplacementTests(unittest.TestCase):
    def test_examples(self) -> None:
        solution = Solution()
        self.assertEqual(solution.characterReplacement("ABAB", 2), 4)
        self.assertEqual(solution.characterReplacement("AABABBA", 1), 4)

    def test_no_replacements_and_single_character(self) -> None:
        solution = Solution()
        self.assertEqual(solution.characterReplacement("A", 0), 1)
        self.assertEqual(solution.characterReplacement("ABAA", 0), 2)
        self.assertEqual(solution.characterReplacement("AAAA", 0), 4)
        self.assertEqual(solution.characterReplacement("ABCD", 0), 1)

    def test_window_shrinks_and_mode_changes(self) -> None:
        solution = Solution()
        self.assertEqual(solution.characterReplacement("BAAAB", 1), 4)
        self.assertEqual(solution.characterReplacement("ABCDE", 1), 2)
        self.assertEqual(solution.characterReplacement("AABABBA", 2), 5)
        self.assertEqual(solution.characterReplacement("ABBBAAC", 1), 4)

    def test_large_inputs(self) -> None:
        solution = Solution()
        s = "AB" * 50000
        self.assertEqual(solution.characterReplacement(s, 0), 1)
        self.assertEqual(solution.characterReplacement(s, 50000), len(s))


if __name__ == "__main__":
    unittest.main()
