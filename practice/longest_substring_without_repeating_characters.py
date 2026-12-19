# Problem: https://leetcode.com/problems/longest-substring-without-repeating-characters/
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        res = 0
        start = 0
        end = 0
        visited = set()
        n = len(s)

        while end < n:
            ch = s[end]

            if ch in visited:
                # Start moving front unless the new character can be acomodated
                while ch in visited:
                    startCh = s[start]
                    visited.remove(startCh)
                    start = start + 1

            #  Mark character visited
            visited.add(ch)

            # Capture the rssult
            res = max(res, end - start + 1)
            end = end + 1

        return res



if __name__ == "__main__":
    for text in ("abcabcbb", "bbbbb", "pwwkew"):
        print(Solution().lengthOfLongestSubstring(text))
