# Problem: https://leetcode.com/problems/longest-repeating-character-replacement/


class Solution:
    # Time: O(n); extra space: O(1) for uppercase English letters.
    def characterReplacement(self, s: str, k: int) -> int:
        counter = {}
        res = 0
        left = 0

        for right, ch in enumerate(s):
            counter[ch] = counter.get(ch, 0) + 1

            while (right - left + 1) - max(counter.values()) > k:
                counter[s[left]] = counter[s[left]] - 1
                left = left + 1

            res = max(res, (right - left + 1))

        return res


if __name__ == "__main__":
    examples = (
        ("ABAB", 2, 4),
        ("AABABBA", 1, 4),
        ("ABAA", 0, 2),
    )
    for s, k, expected in examples:
        print(f"s={s!r}, k={k}: expected={expected}")
        print(f"actual={Solution().characterReplacement(s, k)}")
