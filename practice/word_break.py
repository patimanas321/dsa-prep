# Problem: https://leetcode.com/problems/word-break/
class Solution:
    # RECURSIVE SOLUTION
    # def wordBreak(self, s: str, wordDict: list[str]) -> bool:
    #     n = len(s)
    #     def recurse(i: int) -> bool:
    #         if i == n:
    #             return True

    #         for word in wordDict:
    #             if s.startswith(word, i) and recurse(i + len(word)):
    #                 return True

    #         return False

    #     return recurse(0)

    # DP Solution
    def wordBreak(self, s: str, wordDict: list[str]) -> bool:
        n = len(s)
        dp = [False] * (n + 1)
        dp[n] = True

        for start in range(n - 1, -1, -1):
            for word in wordDict:
                next_index = start + len(word)
                if s.startswith(word, start) and dp[next_index]:
                    dp[start] = True
                    break

        return dp[0]

def main() -> None:
    s = "leetcode"
    word_dict = ["leet", "code"]
    print(Solution().wordBreak(s, word_dict))


if __name__ == "__main__":
    main()
