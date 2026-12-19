import unittest

from practice.group_anagrams import Solution


def normalize_groups(groups: list[list[str]]) -> list[tuple[str, ...]]:
    return sorted(tuple(sorted(group)) for group in groups)


class GroupAnagramsTests(unittest.TestCase):
    def test_example_with_multiple_anagram_groups(self) -> None:
        result = Solution().groupAnagrams(
            ["eat", "tea", "tan", "ate", "nat", "bat"]
        )

        self.assertEqual(
            normalize_groups(result),
            normalize_groups([["bat"], ["nat", "tan"], ["ate", "eat", "tea"]]),
        )

    def test_empty_string(self) -> None:
        self.assertEqual(
            normalize_groups(Solution().groupAnagrams([""])),
            normalize_groups([[""]]),
        )

    def test_single_string(self) -> None:
        self.assertEqual(
            normalize_groups(Solution().groupAnagrams(["a"])),
            normalize_groups([["a"]]),
        )


if __name__ == "__main__":
    unittest.main()
