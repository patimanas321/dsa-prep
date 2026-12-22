# Problem: https://leetcode.com/problems/valid-palindrome-ii/


class Solution:
    # Time: O(n); extra space: O(1).
    def validPalindrome(self, s: str) -> bool:
        left = 0
        right = len(s) - 1

        while left < right:
            if s[left] != s[right]:
                return self.isPalindrome(s, left + 1, right) or self.isPalindrome(s, left, right - 1)
            left += 1
            right -= 1

        return True

    def isPalindrome(self, s: str, left: int, right: int) -> bool:
        while left < right:
            if s[left] != s[right]:
                return False
            left += 1
            right -= 1

        return True


if __name__ == "__main__":
    examples = (
        ("aba", True),
        ("abca", True),
        ("abc", False),
    )
    for s, expected in examples:
        print(f"s={s!r}: expected={expected}")
        print(f"actual={Solution().validPalindrome(s)}")
