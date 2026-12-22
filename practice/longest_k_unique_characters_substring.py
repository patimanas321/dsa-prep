# Problem: https://www.geeksforgeeks.org/problems/longest-k-unique-characters-substring0853/1


class Solution:
    # Time: O(n) expected; extra space: O(min(n, alphabet size)).
    def longestKSubstr(self, s: str, k: int) -> int:
        counts = {}
        left = 0
        longest = -1

        for right, char in enumerate(s):
            counts[char] = counts.get(char, 0) + 1

            while len(counts) > k:
                left_char = s[left]
                counts[left_char] -= 1
                if counts[left_char] == 0:
                    del counts[left_char]
                left += 1

            if len(counts) == k and left <= right:
                longest = max(longest, right - left + 1)

        return longest


if __name__ == "__main__":
    examples = (
        ("aabacbebebe", 3, 7),
        ("aaaa", 2, -1),
        ("aabaaab", 2, 7),
    )
    for s, k, expected in examples:
        print(f"s={s!r}, k={k}: expected={expected}")
        print(f"actual={Solution().longestKSubstr(s, k)}")
