"""Problem: https://leetcode.com/problems/lfu-cache/

What:
Design a cache that evicts the least frequently used key when full. Break
frequency ties by evicting the least recently used key. Capacity must be
positive.

Approach:
Use a key-to-value map, a key-to-frequency map, and an ordered key collection
for each frequency. Track the minimum frequency so eviction can find the
correct key in constant time.
"""

from collections import OrderedDict


class LFUCache:
    def __init__(self, capacity: int) -> None:
        if capacity <= 0:
            raise ValueError("capacity must be positive")

        self._capacity = capacity
        self._values: dict[int, int] = {}
        self._frequencies: dict[int, int] = {}
        # Each frequency bucket orders keys from least to most recently used.
        self._keys_by_frequency: dict[int, OrderedDict[int, None]] = {}
        self._minimum_frequency = 0

    def get(self, key: int) -> int:
        if key not in self._values:
            return -1

        self._increase_frequency(key)
        return self._values[key]

    def put(self, key: int, value: int) -> None:
        # Update the existing value and increment its frequency.
        if key in self._values:
            self._values[key] = value
            self._increase_frequency(key)
            return

        # For a new key, evict the LFU key first if the cache is full.
        if len(self._values) == self._capacity:
            # The first key in the lowest-frequency bucket is the LRU key.
            bucket = self._keys_by_frequency[self._minimum_frequency]
            evicted_key, _ = bucket.popitem(last=False)
            del self._values[evicted_key]
            del self._frequencies[evicted_key]
            if not bucket:
                del self._keys_by_frequency[self._minimum_frequency]

        self._values[key] = value
        self._frequencies[key] = 1
        if 1 not in self._keys_by_frequency:
            self._keys_by_frequency[1] = OrderedDict()
        self._keys_by_frequency[1][key] = None
        self._minimum_frequency = 1

    def _increase_frequency(self, key: int) -> None:
        frequency = self._frequencies[key]
        bucket = self._keys_by_frequency[frequency]
        del bucket[key]

        if not bucket:
            del self._keys_by_frequency[frequency]
            if self._minimum_frequency == frequency:
                self._minimum_frequency = frequency + 1

        new_frequency = frequency + 1
        self._frequencies[key] = new_frequency
        if new_frequency not in self._keys_by_frequency:
            self._keys_by_frequency[new_frequency] = OrderedDict()
        self._keys_by_frequency[new_frequency][key] = None
