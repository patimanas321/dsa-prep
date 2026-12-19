# Problem: https://leetcode.com/problems/find-median-from-data-stream/
import heapq


class MedianFinder:

    def __init__(self):
        self.lower = [] # max Heap
        self.upper = [] # min Heap

        heapq.heapify(self.lower)
        heapq.heapify(self.upper)

    def _pushUpper(self, num):
        heapq.heappush(self.upper, num)

    def _popUpper(self):
        return heapq.heappop(self.upper)

    def _pushLower(self, num):
        heapq.heappush(self.lower, -num)

    def _popLower(self):
        return -heapq.heappop(self.lower)

    def _balance(self):
        self._pushUpper(self._popLower())
        if len(self.upper) > len(self.lower):
            self._pushLower(self._popUpper())

    def addNum(self, num: int) -> None:
        self._pushLower(num)
        self._balance()

    def findMedian(self) -> float:
        if len(self.lower) == len(self.upper):
            return (-self.lower[0] + self.upper[0]) / 2
        else:
            return -self.lower[0]
