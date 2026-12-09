import unittest
from core import *
from validation import require_positive
from invariants import ensure_postcondition

class TestUnit(unittest.TestCase):
    def test_core(self) -> None:
        require_positive(1)
        result = totient_sieve(10)
        self.assertEqual(result.phi, [0, 1, 1, 2, 2, 4, 2, 6, 4, 6, 4])
        self.assertEqual(result.count, 10)
        self.assertEqual(totient_sieve(1).phi, [0, 1])
        self.assertEqual(totient_sieve(0).phi, [0])
        self.assertEqual(totient_sieve(2).phi, [0, 1, 1])
        self.assertEqual(totient_sieve(7).phi[7], 6)
        self.assertRaises(ValidationError, totient_sieve, -1)
        ensure_postcondition(True)

if __name__ == "__main__":
    unittest.main()
