# Problem: https://leetcode.com/problems/top-k-frequent-words/
import heapq
from collections import Counter
from typing import List


class Solution:
    def topKFrequent(self, words: List[str], k: int) -> List[str]:
        counts = Counter(words)
        heap = [(-count, word) for word, count in counts.items()]
        heapq.heapify(heap)

        return [heapq.heappop(heap)[1] for _ in range(k)]



if __name__ == "__main__":
    examples = (
        (["i", "love", "leetcode", "i", "love", "coding"], 2, ["i", "love"]),
        (
            ["the", "day", "is", "sunny", "the", "the", "the", "sunny", "is", "is"],
            4,
            ["the", "is", "sunny", "day"],
        ),
    )
    for words, k, expected in examples:
        print(f"{Solution().topKFrequent(words, k)} (expected {expected})")
