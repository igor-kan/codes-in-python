import unittest
from core import *
from concurrency import parallel_fold_batches

class TestProperties(unittest.TestCase):
    def test_properties(self) -> None:
        chks = parallel_fold_batches([[1, 2], [3, 4]])
        self.assertEqual(len(chks), 2)
        import random
        rng = random.Random(6503)
        tst = TernarySearchTree()
        model = set()
        for _ in range(300):
            word = "".join(rng.choice("abcd") for _ in range(rng.randrange(1, 6)))
            self.assertEqual(tst.insert(word), word not in model)
            model.add(word)
        self.assertEqual(tst.keys(), sorted(model))
        for word in model:
            self.assertTrue(tst.contains(word))
        for prefix in ("a", "ab", "b", "abc", "d"):
            expected = sorted(w for w in model if w.startswith(prefix))
            self.assertEqual(tst.keys(prefix), expected)

if __name__ == "__main__":
    unittest.main()
