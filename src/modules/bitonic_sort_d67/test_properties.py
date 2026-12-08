import unittest
from core import *
from concurrency import parallel_fold_batches

class TestProperties(unittest.TestCase):
    def test_properties(self) -> None:
        chks = parallel_fold_batches([[1, 2], [3, 4]])
        self.assertEqual(len(chks), 2)
        import random
        rng = random.Random(6705)
        for _ in range(60):
            n = rng.randrange(0, 40)
            values = [rng.randrange(-30, 31) for _ in range(n)]
            self.assertEqual(bitonic_sort(values).values, sorted(values))

if __name__ == "__main__":
    unittest.main()
