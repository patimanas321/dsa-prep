# Problem: https://leetcode.com/problems/lru-cache/
from threading import Lock


class Node:
    def __init__(self, key, val):
        self.key = key
        self.val = val
        self.prev = None
        self.next = None

class LRUCache:

    def __init__(self, capacity: int):
        self.map = {}
        self.capacity = capacity
        self.lock = Lock()

        self.recent = Node(0, 0)
        self.oldest = Node(0, 0)

        self.recent.next = self.oldest
        self.oldest.prev = self.recent

    def get(self, key: int) -> int:
        with self.lock:
            node = self.map.get(key)
            if not node:
                return -1

            self.remove(node)
            self.insert(node)

            return node.val

    def put(self, key: int, val: int) -> None:
        with self.lock:
            node = self.map.get(key)
            if not node:
                node = Node(key, val)
            else:
                node.val = val
                self.remove(node)

            self.insert(node)
            self._evict()

    def insert(self, node: Node):
        node.prev = self.recent
        node.next = self.recent.next
        node.next.prev = node
        self.recent.next = node

        self.map[node.key] = node

    def remove(self, node: Node):
        prev = node.prev
        next = node.next

        prev.next = next
        next.prev = prev

        del self.map[node.key]

    def _evict(self):
        while len(self.map) > self.capacity:
            self.remove(self.oldest.prev)



if __name__ == "__main__":
    cache = LRUCache(2)
    cache.put(1, 1)
    cache.put(2, 2)
    print(cache.get(1))
    cache.put(3, 3)
    print(cache.get(2))
    cache.put(4, 4)
    print(cache.get(1))
    print(cache.get(3))
    print(cache.get(4))
