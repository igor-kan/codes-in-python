import unittest
from core import *
from concurrency import parallel_fold_batches

class TestProperties(unittest.TestCase):
    def test_properties(self) -> None:
        chks = parallel_fold_batches([[1, 2], [3, 4]])
        self.assertEqual(len(chks), 2)
        import random
        rng = random.Random(20261201)
        tree = BTree(3)
        seen = set()
        for _ in range(300):
            value = rng.randrange(0, 500)
            if value in seen:
                self.assertFalse(tree.insert(value))
            else:
                self.assertTrue(tree.insert(value))
                seen.add(value)
        self.assertEqual(tree.to_list(), sorted(seen))
        self.assertEqual(len(tree), len(seen))
        for value in range(0, 500):
            self.assertEqual(tree.search(value), value in seen)

if __name__ == "__main__":
    unittest.main()
