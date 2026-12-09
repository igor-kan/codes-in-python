import unittest
from core import *
from concurrency import parallel_fold_batches

class TestProperties(unittest.TestCase):
    def test_properties(self) -> None:
        chks = parallel_fold_batches([[1, 2], [3, 4]])
        self.assertEqual(len(chks), 2)
        import random
        rng = random.Random(6803)
        pool = [2, 3, 5, 7, 11, 13]
        for _ in range(40):
            rng.shuffle(pool)
            k = rng.randrange(1, 5)
            moduli = pool[:k]
            residues = [rng.randrange(0, m) for m in moduli]
            result = chinese_remainder(residues, moduli)
            self.assertTrue(result.consistent)
            modulus = 1
            for m in moduli:
                modulus *= m
            self.assertEqual(result.modulus, modulus)
            self.assertTrue(0 <= result.value < modulus)
            for r, m in zip(residues, moduli):
                self.assertEqual(result.value % m, r % m)

if __name__ == "__main__":
    unittest.main()
