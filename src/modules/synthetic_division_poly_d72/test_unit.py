import unittest
from core import *
from validation import require_positive
from invariants import ensure_postcondition

class TestUnit(unittest.TestCase):
    def test_core(self) -> None:
        require_positive(1)
        result = synthetic_divide([1, -6, 11, -6], 3)
        self.assertEqual(result.quotient, (1.0, -3.0, 2.0))
        self.assertAlmostEqual(result.remainder, 0.0, places=9)
        second = synthetic_divide([2, -4, 0, 7], 2)
        self.assertEqual(second.quotient, (2.0, 0.0, 0.0))
        self.assertAlmostEqual(second.remainder, 7.0, places=9)
        linear = synthetic_divide([1, 0, 1], 1)
        self.assertEqual(linear.quotient, (1.0, 1.0))
        self.assertAlmostEqual(linear.remainder, 2.0, places=9)
        self.assertAlmostEqual(poly_evaluate([1, -6, 11, -6], 3), 0.0, places=9)
        self.assertAlmostEqual(poly_evaluate([2, -4, 0, 7], 2), 7.0, places=9)
        self.assertRaises(ValidationError, synthetic_divide, [], 1)
        self.assertRaises(ValidationError, synthetic_divide, [5], 1)
        self.assertRaises(ValidationError, synthetic_divide, [1, float("inf")], 1)
        self.assertRaises(ValidationError, poly_evaluate, [1, 2], float("nan"))
        self.assertRaises(ValidationError, poly_evaluate, [], 1)
        ensure_postcondition(True)

if __name__ == "__main__":
    unittest.main()
