# Problem: https://leetcode.com/problems/decode-ways/
from functools import lru_cache
from typing import Optional


class Solution:
    mapping = {
        "1": "A",
        "2": "B",
        "3": "C",
        "4": "D",
        "5": "E",
        "6": "F",
        "7": "G",
        "8": "H",
        "9": "I",
        "10": "J",
        "11": "K",
        "12": "L",
        "13": "M",
        "14": "N",
        "15": "O",
        "16": "P",
        "17": "Q",
        "18": "R",
        "19": "S",
        "20": "T",
        "21": "U",
        "22": "V",
        "23": "W",
        "24": "X",
        "25": "Y",
        "26": "Z",
    }

    def decode(self, s: str) -> Optional[str]:
        return self.mapping.get(s, None)

    def isValid(self, s: str) -> bool:
        if len(s) == 1:
            return "1" <= s <= "9"
        if len(s) == 2:
            return "10" <= s <= "26" and "0" <= s[1] <= "9"
        return False

    # Use isValid(...) instead of checking decode(...) is not None.
    def numDecodings(self, s: str) -> int:
        n = len(s)
        dp = [0] * (n + 1)
        dp[0] = 1

        for i in range(1, n+1):
            ways = 0
            if self.decode(s[i - 1]) is not None:
                ways = dp[i - 1]

            if i >= 2 and self.decode(s[i - 2: i]) is not None:
                ways = ways + dp[i - 2]
            dp[i] = ways

        return dp[n]


class SolutionOptimal(Solution):
    # Keep only the previous two counts. Time: O(n), space: O(1).
    def numDecodings(self, s: str) -> int:
        prev2 = 0
        prev1 = 1

        for i in range(1, len(s) + 1):
            ways = 0
            if self.decode(s[i - 1]) is not None:
                ways = prev1

            if i >= 2 and self.decode(s[i - 2: i]) is not None:
                ways = ways + prev2

            prev2 = prev1
            prev1 = ways

        return prev1


class SolutionRecursive(Solution):
    def numDecodings(self, s: str) -> int:
        n = len(s)

        @lru_cache(maxsize=None)
        def recurse(i: int) -> int:
            if i == n:
                return 1

            ways = 0
            if self.decode(s[i]) is not None:
                ways = recurse(i + 1)

            if i + 1 < n and self.decode(s[i:i + 2]) is not None:
                ways = ways + recurse(i + 2)

            return ways

        return recurse(0)


def main() -> None:
    examples = (
        ("12", 2),
        ("226", 3),
        ("06", 0),
    )
    solution = Solution()
    for s, expected in examples:
        result = solution.numDecodings(s)
        print(f"s={s!r}: {result} (expected {expected})")


if __name__ == "__main__":
    main()
