import unittest
from core import *
from concurrency import parallel_fold_batches

class TestProperties(unittest.TestCase):
    def test_properties(self) -> None:
        chks = parallel_fold_batches([[1, 2], [3, 4]])
        self.assertEqual(len(chks), 2)
        c = LruCachePy(3)
        for i in range(10):
            c.put(f"k{i}", i)
        self.assertIsNone(c.get("k0"))
        self.assertEqual(c.get("k9"), 9)

if __name__ == "__main__":
    unittest.main()
