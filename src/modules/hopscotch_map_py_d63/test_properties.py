import unittest
from core import *
from concurrency import parallel_fold_batches

class TestProperties(unittest.TestCase):
    def test_properties(self) -> None:
        chks = parallel_fold_batches([[1, 2], [3, 4]])
        self.assertEqual(len(chks), 2)
        import random
        rng = random.Random(20261130)
        m = HopscotchMap(8)
        ref = {}
        for _ in range(1400):
            op = rng.randrange(0, 10)
            key = rng.randrange(0, 400)
            if op < 6:
                value = rng.randrange(-100000, 100000)
                self.assertTrue(m.put(key, value))
                ref[key] = value
            elif op < 9:
                self.assertEqual(m.remove(key), key in ref)
                ref.pop(key, None)
            else:
                self.assertEqual(m.get(key), ref.get(key))
        self.assertEqual(len(m), len(ref))
        for key, value in ref.items():
            self.assertEqual(m.get(key), value)
            self.assertIn(key, m)
        self.assertEqual(sorted(m.keys()), sorted(ref))
        stats = m.stats()
        self.assertGreaterEqual(stats.capacity, len(ref))
        self.assertLessEqual(stats.load, 0.75)
        self.assertEqual(stats.capacity & (stats.capacity - 1), 0)

if __name__ == "__main__":
    unittest.main()
