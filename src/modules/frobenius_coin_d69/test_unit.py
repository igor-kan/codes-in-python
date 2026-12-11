import unittest
from core import *
from validation import require_positive
from invariants import ensure_postcondition

class TestUnit(unittest.TestCase):
    def test_core(self) -> None:
        require_positive(1)
        r = frobenius_number([2, 5])
        self.assertEqual(r.frobenius, 3)
        self.assertEqual(r.conductor, 5)
        self.assertEqual(len(r.residues), 2)
        self.assertEqual(frobenius_number([6, 9, 20]).frobenius, 43)
        self.assertEqual(frobenius_number([3, 4]).frobenius, 5)
        self.assertRaises(ValidationError, frobenius_number, [])
        self.assertRaises(ValidationError, frobenius_number, [4, 6])
        self.assertRaises(ValidationError, frobenius_number, [0, 3])
        self.assertRaises(ValidationError, frobenius_number, [5])
        ensure_postcondition(True)

if __name__ == "__main__":
    unittest.main()
