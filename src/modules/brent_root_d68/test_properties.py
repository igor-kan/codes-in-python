import unittest
from core import *
from concurrency import parallel_fold_batches

class TestProperties(unittest.TestCase):
    def test_properties(self) -> None:
        chks = parallel_fold_batches([[1, 2], [3, 4]])
        self.assertEqual(len(chks), 2)
        import random
        rng = random.Random(6801)
        for _ in range(30):
            c = rng.randrange(1, 200) + rng.random()
            result = brent_root(lambda x, cc=c: x * x - cc, 0.0, c + 1.0)
            self.assertLess(abs(result.root * result.root - c), 1e-6)
            self.assertTrue(0.0 <= result.root <= c + 1.0)
            self.assertRaises(
                ValidationError,
                brent_root,
                lambda x, cc=c: x * x + cc,
                -1.0,
                1.0,
            )

if __name__ == "__main__":
    unittest.main()
