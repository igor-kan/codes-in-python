import unittest
from core import *
from concurrency import parallel_fold_batches

class TestProperties(unittest.TestCase):
    def test_properties(self) -> None:
        chks = parallel_fold_batches([[1, 2], [3, 4]])
        self.assertEqual(len(chks), 2)
        import random
        rng = random.Random(6702)
        for _ in range(50):
            n = rng.randrange(1, 30)
            values = [rng.randrange(-15, 16) for _ in range(n)]
            ordered = sorted(values)
            for _ in range(4):
                k = rng.randrange(0, n)
                result = median_of_medians_kth(values, k)
                self.assertEqual(result.value, ordered[k])

if __name__ == "__main__":
    unittest.main()
