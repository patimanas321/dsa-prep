# Problem: https://leetcode.com/problems/group-anagrams/
from typing import List


class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {}

        for word in strs:
            signature = self.getSignature(word)
            if signature in groups:
                groups[signature].append(word)
            else:
                groups[signature] = [word]

        return list(groups.values())

    def getSignature(self, word: str) -> tuple:
        counts = [0] * 26
        for ch in word:
            counts[ord(ch) - ord("a")] += 1

        return tuple(counts)  # hashable, alphabet order is preserved


if __name__ == "__main__":
    strs = ["eat", "tea", "tan", "ate", "nat", "bat"]
    print(Solution().groupAnagrams(strs))
