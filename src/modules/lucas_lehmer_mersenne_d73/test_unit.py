import unittest
from core import *
from validation import require_positive
from invariants import ensure_postcondition

class TestUnit(unittest.TestCase):
    def test_core(self) -> None:
        require_positive(1)
        self.assertEqual(lucas_lehmer(2), LucasLehmerResult(2, 3, 0, True))
        self.assertEqual(lucas_lehmer(3), LucasLehmerResult(3, 7, 1, True))
        self.assertEqual(lucas_lehmer(5), LucasLehmerResult(5, 31, 3, True))
        self.assertEqual(lucas_lehmer(7), LucasLehmerResult(7, 127, 5, True))
        self.assertEqual(lucas_lehmer(11), LucasLehmerResult(11, 2047, 9, False))
        self.assertEqual(lucas_lehmer(13), LucasLehmerResult(13, 8191, 11, True))
        self.assertTrue(lucas_lehmer(17).is_prime)
        self.assertTrue(lucas_lehmer(19).is_prime)
        self.assertFalse(lucas_lehmer(23).is_prime)
        self.assertTrue(lucas_lehmer(31).is_prime)
        self.assertTrue(lucas_lehmer(61).is_prime)
        self.assertFalse(lucas_lehmer(4).is_prime)
        self.assertEqual(lucas_lehmer(4).iterations, 0)
        self.assertRaises(ValidationError, lucas_lehmer, 1)
        self.assertRaises(ValidationError, lucas_lehmer, True)
        self.assertRaises(ValidationError, lucas_lehmer, 7.0)
        self.assertRaises(ValidationError, lucas_lehmer, "7")
        ensure_postcondition(True)

if __name__ == "__main__":
    unittest.main()
