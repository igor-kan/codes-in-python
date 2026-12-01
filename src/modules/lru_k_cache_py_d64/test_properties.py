import unittest
from core import *
from concurrency import parallel_fold_batches

class TestProperties(unittest.TestCase):
    def test_properties(self) -> None:
        chks = parallel_fold_batches([[1, 2], [3, 4]])
        self.assertEqual(len(chks), 2)
        import random
        rng = random.Random(4242)
        cache = LRUKCache(5, 2)
        model = {}
        for _ in range(500):
            key = rng.randrange(0, 20)
            if rng.randrange(0, 2) == 0:
                value = rng.randrange(-100, 100)
                cache.put(key, value)
                model[key] = value
            else:
                cache.get(key)
            self.assertLessEqual(len(cache), 5)
        for key in cache.keys():
            self.assertEqual(cache.get(key), model[key])

if __name__ == "__main__":
    unittest.main()
