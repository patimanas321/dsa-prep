# Problem: https://leetcode.com/problems/find-all-anagrams-in-a-string/


class Solution:
    # Time: O(n + m); extra space: O(1), excluding output, for a fixed alphabet.
    def findAnagrams(self, s: str, p: str) -> list[int]:
        if len(p) > len(s):
            return []

        pattern_counts = [0] * 26
        window_counts = [0] * 26
        for char in p:
            pattern_counts[ord(char) - ord("a")] += 1

        result = []
        for right, char in enumerate(s):
            window_counts[ord(char) - ord("a")] += 1

            if right >= len(p):
                outgoing = s[right - len(p)]
                window_counts[ord(outgoing) - ord("a")] -= 1

            if right >= len(p) - 1 and window_counts == pattern_counts:
                result.append(right - len(p) + 1)

        return result


if __name__ == "__main__":
    examples = (
        ("cbaebabacd", "abc", [0, 6]),
        ("abab", "ab", [0, 1, 2]),
        ("a", "b", []),
    )
    for s, p, expected in examples:
        print(f"s={s!r}, p={p!r}: expected={expected}")
        print(f"actual={Solution().findAnagrams(s, p)}")
