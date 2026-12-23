import unittest
from core import *
from concurrency import parallel_fold_batches

class TestProperties(unittest.TestCase):
    def test_properties(self) -> None:
        chks = parallel_fold_batches([[1, 2], [3, 4]])
        self.assertEqual(len(chks), 2)
        p, q = [2, -1, 3, 1], [1, 4, -2]
        got = poly_convolve(p, q).coeffs
        ref = [0] * (len(p) + len(q) - 1)
        for i, a in enumerate(p):
            for j, b in enumerate(q):
                ref[i + j] += a * b
        self.assertEqual(got, tuple(ref))

if __name__ == "__main__":
    unittest.main()
