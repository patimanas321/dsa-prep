import unittest

from practice.valid_anagram import Solution


class ValidAnagramTests(unittest.TestCase):
    def test_examples(self) -> None:
        solution = Solution()
        self.assertTrue(solution.isAnagram("anagram", "nagaram"))
        self.assertFalse(solution.isAnagram("rat", "car"))

    def test_lengths_and_frequencies(self) -> None:
        solution = Solution()
        self.assertTrue(solution.isAnagram("a", "a"))
        self.assertFalse(solution.isAnagram("a", "aa"))
        self.assertFalse(solution.isAnagram("aacc", "ccac"))
        self.assertTrue(solution.isAnagram("aabbz", "zabab"))

    def test_long_inputs(self) -> None:
        solution = Solution()
        self.assertTrue(solution.isAnagram("a" * 25000 + "z" * 25000, "z" * 25000 + "a" * 25000))
        self.assertFalse(solution.isAnagram("a" * 50000, "a" * 49999 + "b"))


if __name__ == "__main__":
    unittest.main()
