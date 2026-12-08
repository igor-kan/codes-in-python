import unittest
from core import *
from concurrency import parallel_fold_batches

class TestProperties(unittest.TestCase):
    def test_properties(self) -> None:
        chks = parallel_fold_batches([[1, 2], [3, 4]])
        self.assertEqual(len(chks), 2)
        import random
        rng = random.Random(6701)
        for _ in range(30):
            n = rng.randrange(0, 6)
            base = list(range(n))
            prefs_a = []
            prefs_b = []
            for _ in range(n):
                perm = base[:]
                rng.shuffle(perm)
                prefs_a.append(perm)
                perm2 = base[:]
                rng.shuffle(perm2)
                prefs_b.append(perm2)
            result = stable_marriage(prefs_a, prefs_b)
            self.assertEqual(len(result.pairs), n)
            self.assertEqual(result.unmatched, 0)
            self.assertEqual(sorted(p for p, _ in result.pairs), base)
            self.assertEqual(sorted(b for _, b in result.pairs), base)
            self.assertFalse(has_blocking_pair(prefs_a, prefs_b, result.pairs))

if __name__ == "__main__":
    unittest.main()
