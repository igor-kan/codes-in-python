import unittest
from core import *
from concurrency import parallel_fold_batches

class TestProperties(unittest.TestCase):
    def test_properties(self) -> None:
        chks = parallel_fold_batches([[1, 2], [3, 4]])
        self.assertEqual(len(chks), 2)
        import random
        rng = random.Random(7103)
        alphabet = "abcde"
        for _ in range(60):
            len_a = rng.randrange(0, 8)
            len_b = rng.randrange(0, 8)
            a = "".join(rng.choice(alphabet) for _ in range(len_a))
            b = "".join(rng.choice(alphabet) for _ in range(len_b))
            jaro = jaro_similarity(a, b)
            winkler = jaro_winkler_similarity(a, b)
            self.assertGreaterEqual(jaro, 0.0)
            self.assertLessEqual(jaro, 1.0)
            self.assertGreaterEqual(winkler, jaro - 1e-12)
            self.assertLessEqual(winkler, 1.0)
            self.assertAlmostEqual(jaro_similarity(b, a), jaro, places=12)
            self.assertAlmostEqual(jaro_winkler_similarity(b, a), winkler, places=12)
            summary = jaro_winkler_summary(a, b)
            self.assertAlmostEqual(summary.jaro, jaro, places=12)
            self.assertAlmostEqual(summary.winkler, winkler, places=12)
            self.assertEqual(jaro_similarity(a, a), 1.0)

if __name__ == "__main__":
    unittest.main()
