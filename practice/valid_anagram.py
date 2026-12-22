# Problem: https://leetcode.com/problems/valid-anagram/


class Solution:
    # Time: O(n); extra space: O(1) for the lowercase English alphabet.
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        counts = [0] * 26
        for s_char, t_char in zip(s, t):
            counts[ord(s_char) - ord("a")] += 1
            counts[ord(t_char) - ord("a")] -= 1

        return all(count == 0 for count in counts)


if __name__ == "__main__":
    examples = (
        ("anagram", "nagaram", True),
        ("rat", "car", False),
        ("a", "a", True),
    )
    for s, t, expected in examples:
        print(f"s={s!r}, t={t!r}: expected={expected}")
        print(f"actual={Solution().isAnagram(s, t)}")
