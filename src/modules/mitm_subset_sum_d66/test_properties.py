import unittest
from core import *
from concurrency import parallel_fold_batches

class TestProperties(unittest.TestCase):
    def test_properties(self) -> None:
        chks = parallel_fold_batches([[1, 2], [3, 4]])
        self.assertEqual(len(chks), 2)
        import random
        rng = random.Random(6602)
        for _ in range(40):
            n = rng.randrange(0, 12)
            values = [rng.randrange(-9, 10) for _ in range(n)]
            target = rng.randrange(-20, 21)
            sums = brute_subset_sums(values)
            result = mitm_subset_sum(values, target)
            self.assertEqual(result.found, target in sums)
            best = min(abs(value - target) for value in sums)
            self.assertEqual(abs(result.closest - target), best)

if __name__ == "__main__":
    unittest.main()
