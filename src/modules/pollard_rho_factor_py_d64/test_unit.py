import unittest
from core import *
from validation import require_positive
from invariants import ensure_postcondition

class TestUnit(unittest.TestCase):
    def test_core(self) -> None:
        require_positive(1)
        self.assertEqual(factorize(10403), [101, 103])
        self.assertEqual(factorize(8051), [83, 97])
        self.assertEqual(factorize(1024), [2] * 10)
        self.assertTrue(is_prime(1000003))
        self.assertFalse(is_prime(1000001))
        self.assertRaises(ValidationError, factorize, 1)
        self.assertEqual(factor_stats(10403).total, 2)
        ensure_postcondition(True)

if __name__ == "__main__":
    unittest.main()
