# Problem: https://leetcode.com/problems/design-hit-counter/
from asyncio import Lock
from collections import deque
from concurrent.futures import ThreadPoolExecutor
from threading import Lock

class Hit:
    def __init__(self, timeStamp, prevHits = 0, currHits = 0):
        self.prevHits = prevHits
        self.currHits = currHits
        self.timeStamp = timeStamp

    def total(self):
        return self.currHits + self.prevHits

class HitCounter:
    WINDOW = 300

    def __init__(self):
        self.entries = deque()
        self.lock = Lock()
    
    def hit(self, timeStamp):
        with self.lock:
            self._evict(timeStamp)

            if not self.entries:
                self.entries.append(Hit(timeStamp, 0, 1))
                return

            # Entry already exists
            if self.entries[-1].timeStamp == timeStamp:
                self.entries[-1].currHits = self.entries[-1].currHits + 1
                return

            # All new entry
            prev = self.entries[-1].prevHits + self.entries[-1].currHits
            self.entries.append(Hit(timeStamp, prev, 1))

    def getHits(self, timeStamp):
        with self.lock:
            self._evict(timeStamp)

            if not self.entries:
                return 0

            oldest = self.entries[0]
            newest = self.entries[-1]

            return newest.currHits + newest.prevHits - oldest.prevHits

    def _evict(self, timeStamp):
        while self.entries and self.entries[0].timeStamp <= (timeStamp - self.WINDOW):
            self.entries.popleft()

if __name__ == "__main__":
    counter = HitCounter()

    with ThreadPoolExecutor(max_workers=20) as pool:
        futures = [pool.submit(counter.hit, 10) for _ in range(10_000)]

    for f in futures:
        f.result()   # re-raises any exception from the thread

    print(counter.getHits(10))
    print(counter.getHits(309))
    print(counter.getHits(310))