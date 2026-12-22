# Problem: https://leetcode.com/problems/is-subsequence/


class Solution:
    # Time: O(len(t)); extra space: O(1).
    def isSubsequence(self, s: str, t: str) -> bool:
        s_index = 0
        t_index = 0

        while s_index < len(s) and t_index < len(t):
            if s[s_index] == t[t_index]:
                s_index += 1
            t_index += 1

        return s_index == len(s)


if __name__ == "__main__":
    examples = (
        ("abc", "ahbgdc", True),
        ("axc", "ahbgdc", False),
        ("", "abc", True),
    )
    for s, t, expected in examples:
        print(f"s={s!r}, t={t!r}: expected={expected}")
        print(f"actual={Solution().isSubsequence(s, t)}")
