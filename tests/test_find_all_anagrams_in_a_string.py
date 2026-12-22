import unittest

from practice.find_all_anagrams_in_a_string import Solution


class FindAllAnagramsTests(unittest.TestCase):
    def test_examples(self) -> None:
        solution = Solution()
        self.assertEqual(solution.findAnagrams("cbaebabacd", "abc"), [0, 6])
        self.assertEqual(solution.findAnagrams("abab", "ab"), [0, 1, 2])

    def test_short_and_equal_length_inputs(self) -> None:
        solution = Solution()
        self.assertEqual(solution.findAnagrams("a", "a"), [0])
        self.assertEqual(solution.findAnagrams("a", "b"), [])
        self.assertEqual(solution.findAnagrams("ab", "abc"), [])
        self.assertEqual(solution.findAnagrams("bca", "abc"), [0])

    def test_repeated_characters_and_overlapping_windows(self) -> None:
        solution = Solution()
        self.assertEqual(solution.findAnagrams("aaaa", "aa"), [0, 1, 2])
        self.assertEqual(solution.findAnagrams("baa", "aa"), [1])
        self.assertEqual(solution.findAnagrams("aabab", "aab"), [0, 1])
        self.assertEqual(solution.findAnagrams("abab", "aa"), [])

    def test_matches_at_both_ends(self) -> None:
        self.assertEqual(Solution().findAnagrams("abzzba", "ab"), [0, 4])


if __name__ == "__main__":
    unittest.main()
