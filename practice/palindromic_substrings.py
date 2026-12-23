# Problem: https://leetcode.com/problems/palindromic-substrings/


class Solution:
    # Time: O(n^2); extra space: O(1).
    def countSubstrings(self, s: str) -> int:
        """Expand around every character and gap to count palindromes.

        For "aaa", odd centers contribute 1 + 2 + 1 and even centers
        contribute 1 + 1 + 0, for 6 total. Equal substrings at different
        positions count separately.
        """
        count = 0

        for center in range(len(s)):
            count += self.countFromCenter(s, center, center)  # odd length
            count += self.countFromCenter(s, center, center + 1)  # even length

        return count

    def countFromCenter(self, s: str, left: int, right: int) -> int:
        count = 0
        while left >= 0 and right < len(s) and s[left] == s[right]:
            count += 1
            left -= 1
            right += 1

        return count


if __name__ == "__main__":
    examples = (
        ("abc", 3),
        ("aaa", 6),
        ("abba", 6),
    )
    for s, expected in examples:
        print(f"s={s!r}: expected={expected}")
        print(f"actual={Solution().countSubstrings(s)}")
