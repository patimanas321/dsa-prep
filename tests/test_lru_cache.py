from concurrent.futures import ThreadPoolExecutor
import unittest

from practice.lru_cache import LRUCache


class LRUCacheTests(unittest.TestCase):
    def test_get_updates_recency_before_eviction(self) -> None:
        cache = LRUCache(2)
        cache.put(1, 1)
        cache.put(2, 2)

        self.assertEqual(cache.get(1), 1)
        cache.put(3, 3)

        self.assertEqual(cache.get(2), -1)
        self.assertEqual(cache.get(1), 1)
        self.assertEqual(cache.get(3), 3)

    def test_concurrent_operations_preserve_list_and_map(self) -> None:
        capacity = 64
        cache = LRUCache(capacity)

        def access(key: int) -> None:
            cache.put(key, key)
            cache.get(key)

        with ThreadPoolExecutor(max_workers=8) as pool:
            list(pool.map(access, range(1000)))

        self.assertEqual(len(cache.map), capacity)
        node = cache.recent
        count = 0
        while node.next is not cache.oldest:
            next_node = node.next
            self.assertIs(next_node.prev, node)
            self.assertIs(next_node.next.prev, next_node)
            self.assertIs(cache.map[next_node.key], next_node)
            node = next_node
            count += 1

        self.assertEqual(count, capacity)
        self.assertIs(cache.oldest.prev, node)


if __name__ == "__main__":
    unittest.main()
