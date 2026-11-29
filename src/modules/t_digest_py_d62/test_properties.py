import unittest
from core import *
from concurrency import parallel_fold_batches

class TestProperties(unittest.TestCase):
    def test_properties(self) -> None:
        chks = parallel_fold_batches([[1, 2], [3, 4]])
        self.assertEqual(len(chks), 2)
        digest = TDigest(80.0)
        for i in range(600):
            digest.add((i * 37) % 211, 1.0)
        probs = [i / 40.0 for i in range(41)]
        values = [digest.quantile(p) for p in probs]
        for left, right in zip(values, values[1:]):
            self.assertLessEqual(left, right)
        left = TDigest(90.0)
        right = TDigest(90.0)
        for i in range(250):
            left.add(i)
            right.add(i + 250)
        merged = left.merge(right)
        self.assertEqual(merged.count, 500.0)
        self.assertLess(abs(merged.quantile(0.5) - 249.5), 20.0)
        sample = TDigest(120.0)
        for i in range(300):
            sample.add(i, 2.0)
        self.assertEqual(sample.count, 600.0)
        self.assertGreaterEqual(sample.summary().centroids, 1)

if __name__ == "__main__":
    unittest.main()
