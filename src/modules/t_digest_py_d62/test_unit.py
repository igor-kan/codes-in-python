import unittest
from core import *
from validation import require_positive
from invariants import ensure_postcondition

class TestUnit(unittest.TestCase):
    def test_core(self) -> None:
        require_positive(1)
        digest = TDigest(100.0)
        for value in range(1000):
            digest.add(value)
        self.assertEqual(digest.count, 1000.0)
        self.assertLess(abs(digest.quantile(0.5) - 500.0), 25.0)
        self.assertLess(abs(digest.quantile(0.1) - 100.0), 25.0)
        self.assertLess(abs(digest.quantile(0.9) - 900.0), 25.0)
        self.assertEqual(digest.quantile(0.0), 0.0)
        self.assertEqual(digest.quantile(1.0), 999.0)
        summary = digest.summary()
        self.assertEqual(summary.count, 1000)
        self.assertEqual(summary.minimum, 0.0)
        self.assertEqual(summary.maximum, 999.0)
        self.assertLessEqual(summary.centroids, 1000)
        self.assertGreaterEqual(summary.centroids, 10)
        empty = TDigest()
        with self.assertRaises(ValidationError):
            empty.quantile(0.5)
        with self.assertRaises(ValidationError):
            digest.quantile(1.5)
        with self.assertRaises(ValidationError):
            digest.add(float("nan"))
        with self.assertRaises(ValidationError):
            digest.add(1.0, 0.0)
        ensure_postcondition(True)

if __name__ == "__main__":
    unittest.main()
