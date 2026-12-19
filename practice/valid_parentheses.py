# Problem: https://leetcode.com/problems/valid-parentheses/
class Solution:
    def isValid(self, s: str) -> bool:
        closing_for = {"(": ")", "[": "]", "{": "}"}
        stack = []

        for ch in s:
            if ch in closing_for:
                stack.append(closing_for[ch])
            elif not stack or stack.pop() != ch:
                return False

        return not stack


if __name__ == "__main__":
    for text in ("()", "()[]{}", "(]", "([)]", "{[]}"):
        print(Solution().isValid(text))
