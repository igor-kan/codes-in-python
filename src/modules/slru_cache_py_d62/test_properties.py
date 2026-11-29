import unittest
from core import *
from concurrency import parallel_fold_batches

class TestProperties(unittest.TestCase):
    def test_properties(self) -> None:
        chks = parallel_fold_batches([[1, 2], [3, 4]])
        self.assertEqual(len(chks), 2)
        import random
        rng = random.Random(7001)
        cache = SegmentedLruCache(8, 0.75)
        store = {}
        gets = 0
        for _ in range(2000):
            key = rng.randrange(40)
            if rng.random() < 0.5:
                value = rng.randrange(1000)
                cache.put(key, value)
                store[key] = value
            else:
                present = key in cache
                value = cache.get(key)
                gets += 1
                if present:
                    self.assertEqual(value, store[key])
            self.assertLessEqual(len(cache), cache.capacity)
            self.assertLessEqual(len(cache._protected), cache.protected_cap)
            self.assertLessEqual(len(cache._probation), cache.probation_cap)
            self.assertTrue(set(cache._protected).isdisjoint(cache._probation))
            stats = cache.stats()
            self.assertEqual(stats.hits + stats.misses, gets)
            self.assertEqual(stats.protected + stats.probation, len(cache))

if __name__ == "__main__":
    unittest.main()
