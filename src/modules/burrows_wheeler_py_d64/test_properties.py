import unittest
from core import *
from concurrency import parallel_fold_batches

class TestProperties(unittest.TestCase):
    def test_properties(self) -> None:
        chks = parallel_fold_batches([[1, 2], [3, 4]])
        self.assertEqual(len(chks), 2)
        import random
        rng = random.Random(31415)
        for _ in range(60):
            length = rng.randrange(0, 24)
            text = "".join(rng.choice("abc$") for _ in range(length))
            transformed, primary = bwt_transform(text)
            self.assertEqual(len(transformed), len(text))
            self.assertTrue(0 <= primary < max(1, len(text)))
            self.assertEqual(bwt_inverse(transformed, primary), text)

if __name__ == "__main__":
    unittest.main()
