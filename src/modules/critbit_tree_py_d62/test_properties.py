import unittest
from core import *
from concurrency import parallel_fold_batches

class TestProperties(unittest.TestCase):
    def test_properties(self) -> None:
        chks = parallel_fold_batches([[1, 2], [3, 4]])
        self.assertEqual(len(chks), 2)
        import random
        rng = random.Random(20261129)
        tree = CritBitTree()
        ref = set()
        for _ in range(300):
            length = rng.randrange(0, 9)
            key = bytes(rng.randrange(1, 256) for _ in range(length))
            if key in ref:
                self.assertFalse(tree.insert(key))
            else:
                ref.add(key)
                self.assertTrue(tree.insert(key))
        self.assertEqual(tree.keys(), sorted(ref))
        for key in list(ref)[:120]:
            self.assertTrue(tree.discard(key))
            ref.remove(key)
        self.assertEqual(tree.keys(), sorted(ref))
        for key in list(ref)[:50]:
            self.assertIn(key, tree)
        for i in range(200):
            probe = b"absent-" + str(i).encode()
            self.assertEqual(tree.contains(probe), probe in ref)

if __name__ == "__main__":
    unittest.main()
