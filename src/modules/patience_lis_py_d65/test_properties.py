import unittest
from core import *
from concurrency import parallel_fold_batches

class TestProperties(unittest.TestCase):
    def test_properties(self) -> None:
        chks = parallel_fold_batches([[1, 2], [3, 4]])
        self.assertEqual(len(chks), 2)
        import random
        rng = random.Random(6505)
        for _ in range(60):
            n = rng.randrange(0, 40)
            values = [rng.randrange(0, 100) for _ in range(n)]
            sequence = lis_sequence(values)
            self.assertEqual(lis_length(values), len(sequence))
            for i in range(1, len(sequence)):
                self.assertLess(sequence[i - 1], sequence[i])
            pos = 0
            for value in sequence:
                while pos < n and values[pos] != value:
                    pos += 1
                self.assertLess(pos, n)
                pos += 1
            if n <= 20:
                best = [1] * n
                for i in range(n):
                    for j in range(i):
                        if values[j] < values[i]:
                            best[i] = max(best[i], best[j] + 1)
                expected = max(best) if n else 0
                self.assertEqual(len(sequence), expected)

if __name__ == "__main__":
    unittest.main()
