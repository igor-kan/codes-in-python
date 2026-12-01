import unittest
from core import *
from concurrency import parallel_fold_batches

class TestProperties(unittest.TestCase):
    def test_properties(self) -> None:
        chks = parallel_fold_batches([[1, 2], [3, 4]])
        self.assertEqual(len(chks), 2)
        import random
        rng = random.Random(2026)
        for _ in range(40):
            text = "".join(rng.choice("ab") for _ in range(rng.randrange(0, 40)))
            pat = "".join(rng.choice("ab") for _ in range(rng.randrange(1, 5)))
            naive = [i for i in range(len(text) - len(pat) + 1) if text[i:i + len(pat)] == pat]
            self.assertEqual(kmp_search(text, pat), naive)
            lps = build_lps(pat)
            for i, value in enumerate(lps):
                self.assertLessEqual(value, i)

if __name__ == "__main__":
    unittest.main()
