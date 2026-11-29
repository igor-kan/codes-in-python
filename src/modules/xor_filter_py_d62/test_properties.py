import unittest
from core import *
from concurrency import parallel_fold_batches

class TestProperties(unittest.TestCase):
    def test_properties(self) -> None:
        chks = parallel_fold_batches([[1, 2], [3, 4]])
        self.assertEqual(len(chks), 2)
        for count in (1, 3, 17, 64, 150):
            keys = [b"key-" + str(i).encode() for i in range(count)]
            filt = XorFilter(keys)
            for key in keys:
                self.assertTrue(filt.contains(key))
            misses = sum(1 for i in range(600) if filt.contains(b"probe-" + str(i).encode()))
            self.assertLess(misses / 600.0, 0.20)
            again = XorFilter(keys)
            for key in keys:
                self.assertTrue(again.contains(key))
            dedup = XorFilter([b"same", b"same", b"same"])
            self.assertEqual(len(dedup), 1)
            self.assertTrue(dedup.contains(b"same"))

if __name__ == "__main__":
    unittest.main()
