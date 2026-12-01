import unittest
from core import *
from concurrency import parallel_fold_batches

class TestProperties(unittest.TestCase):
    def test_properties(self) -> None:
        chks = parallel_fold_batches([[1, 2], [3, 4]])
        self.assertEqual(len(chks), 2)
        import random
        rng = random.Random(99)
        sl = SkipList(3)
        model = {}
        for _ in range(400):
            key = rng.randrange(0, 120)
            op = rng.randrange(0, 3)
            if op < 2:
                value = rng.randrange(-1000, 1000)
                self.assertEqual(sl.put(key, value), key not in model)
                model[key] = value
            else:
                self.assertEqual(sl.remove(key), key in model)
                model.pop(key, None)
        self.assertEqual(sl.items(), sorted(model.items()))
        for key in range(0, 120):
            self.assertEqual(sl.get(key), model.get(key))

if __name__ == "__main__":
    unittest.main()
