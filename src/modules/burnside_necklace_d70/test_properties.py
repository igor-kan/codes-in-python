import unittest
from core import *
from concurrency import parallel_fold_batches

class TestProperties(unittest.TestCase):
    def test_properties(self) -> None:
        chks = parallel_fold_batches([[1, 2], [3, 4]])
        self.assertEqual(len(chks), 2)
        import itertools
        for n in range(1, 6):
            for k in range(1, 4):
                seen = set()
                for tup in itertools.product(range(k), repeat=n):
                    best = min(tup[i:] + tup[:i] for i in range(n))
                    seen.add(best)
                want = len(seen)
                self.assertEqual(count_necklaces(n, k), want)
                brace = count_bracelets(n, k)
                self.assertLessEqual(brace, want)
                self.assertGreaterEqual(brace, 1)

if __name__ == "__main__":
    unittest.main()
