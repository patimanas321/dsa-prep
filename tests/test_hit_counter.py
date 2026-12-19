from concurrent.futures import ThreadPoolExecutor
import unittest

from practice.hit_counter import HitCounter


class HitCounterTests(unittest.TestCase):
    def test_empty_counter_returns_zero(self) -> None:
        self.assertEqual(HitCounter().getHits(100), 0)

    def test_counts_hits_within_the_window(self) -> None:
        counter = HitCounter()
        counter.hit(10)
        counter.hit(10)
        counter.hit(11)

        self.assertEqual(counter.getHits(11), 3)
        self.assertEqual(counter.getHits(309), 3)

    def test_hits_expire_after_300_seconds(self) -> None:
        counter = HitCounter()
        counter.hit(10)
        counter.hit(10)
        counter.hit(11)

        self.assertEqual(counter.getHits(310), 1)
        self.assertEqual(counter.getHits(311), 0)

    def test_hit_after_expiration_starts_a_new_window(self) -> None:
        counter = HitCounter()
        counter.hit(10)

        self.assertEqual(counter.getHits(310), 0)
        counter.hit(311)

        self.assertEqual(counter.getHits(311), 1)
        self.assertEqual(counter.getHits(611), 0)

    def test_concurrent_hits_are_counted(self) -> None:
        counter = HitCounter()

        with ThreadPoolExecutor(max_workers=8) as pool:
            list(pool.map(counter.hit, [42] * 1000))

        self.assertEqual(counter.getHits(42), 1000)


if __name__ == "__main__":
    unittest.main()
