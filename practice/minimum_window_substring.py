# Problem: https://leetcode.com/problems/minimum-window-substring/


class SolutionCountCheck:
    # Time: O(n * d + m); extra space: O(Sigma), excluding output.
    # n = len(s), m = len(t), d = distinct characters in t.
    def minWindow(self, s: str, t: str) -> str:
        if t == "":
            return ""

        tCounter = {}
        for ch in t:
            tCounter[ch] = tCounter.get(ch, 0) + 1

        resStart = 0
        resLen = float("inf")
        sCounter = {}
        start = 0
        end = 0

        while end < len(s):
            sCounter[s[end]] = sCounter.get(s[end], 0) + 1

            while self.isValidWindow(tCounter, sCounter):
                windowLen = end - start + 1
                if windowLen < resLen:
                    resStart = start
                    resLen = windowLen

                sCounter[s[start]] = sCounter[s[start]] - 1
                start = start + 1

            end = end + 1

        if resLen == float("inf"):
            return ""

        return s[resStart:resStart + resLen]

    def isValidWindow(self, tCounter: dict[str, int], sCounter: dict[str, int]) -> bool:
        for key in tCounter:
            if sCounter.get(key, 0) < tCounter[key]:
                return False

        return True


class Solution:
    # Time: O(n + m); extra space: O(Sigma), excluding output.
    def minWindow(self, s: str, t: str) -> str:
        if t == "":
            return ""

        tCounter = {}
        for ch in t:
            tCounter[ch] = tCounter.get(ch, 0) + 1

        resStart = 0
        resLen = float("inf")
        sCounter = {}
        start = 0
        end = 0
        have = 0
        need = len(tCounter)

        while end < len(s):
            sCounter[s[end]] = sCounter.get(s[end], 0) + 1

            if s[end] in tCounter and sCounter[s[end]] == tCounter[s[end]]:
                have = have + 1

            while have == need:
                windowLen = end - start + 1
                if windowLen < resLen:
                    resStart = start
                    resLen = windowLen

                sCounter[s[start]] = sCounter[s[start]] - 1
                if s[start] in tCounter and sCounter[s[start]] < tCounter[s[start]]:
                    have = have - 1
                start = start + 1

            end = end + 1

        if resLen == float("inf"):
            return ""

        return s[resStart:resStart + resLen]


if __name__ == "__main__":
    examples = (
        ("ADOBECODEBANC", "ABC", "BANC"),
        ("a", "a", "a"),
        ("a", "aa", ""),
    )
    for s, t, expected in examples:
        print(f"s={s!r}, t={t!r}: expected={expected}")
        print(f"SolutionCountCheck={SolutionCountCheck().minWindow(s, t)!r}")
        print(f"Solution={Solution().minWindow(s, t)!r}")
