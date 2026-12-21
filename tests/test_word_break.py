import unittest

from practice.word_break import Solution, SolutionRecursive


class WordBreakTests(unittest.TestCase):
    def test_can_segment_string(self) -> None:
        self.assertTrue(Solution().wordBreak("leetcode", ["leet", "code"]))

    def test_can_reuse_dictionary_words(self) -> None:
        self.assertTrue(
            Solution().wordBreak("applepenapple", ["apple", "pen"])
        )

    def test_cannot_segment_string(self) -> None:
        self.assertFalse(
            Solution().wordBreak(
                "catsandog", ["cats", "dog", "sand", "and", "cat"]
            )
        )

    def test_valid_segmentation_does_not_depend_on_first_match(self) -> None:
        self.assertTrue(Solution().wordBreak("aaaaaaa", ["aaaa", "aaa"]))

    def test_recursive_solution(self) -> None:
        solution = SolutionRecursive()
        self.assertTrue(solution.wordBreak("leetcode", ["leet", "code"]))
        self.assertTrue(solution.wordBreak("aaaaaaa", ["aaaa", "aaa"]))
        self.assertFalse(solution.wordBreak("catsandog", ["cats", "dog", "sand", "and", "cat"]))


if __name__ == "__main__":
    unittest.main()
