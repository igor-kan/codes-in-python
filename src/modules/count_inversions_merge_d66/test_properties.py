import unittest
from core import *
from concurrency import parallel_fold_batches

class TestProperties(unittest.TestCase):
    def test_properties(self) -> None:
        chks = parallel_fold_batches([[1, 2], [3, 4]])
        self.assertEqual(len(chks), 2)
        import random
        rng = random.Random(6605)
        for _ in range(40):
            n = rng.randrange(0, 40)
            values = [rng.randrange(-20, 21) for _ in range(n)]
            result = count_inversions(values)
            brute = 0
            for i in range(n):
                for j in range(i + 1, n):
                    if values[i] > values[j]:
                        brute += 1
            self.assertEqual(result.count, brute)
            self.assertEqual(result.sorted_values, sorted(values))

if __name__ == "__main__":
    unittest.main()
