import unittest
from core import *
from validation import require_positive
from invariants import ensure_postcondition

class TestUnit(unittest.TestCase):
    def test_core(self) -> None:
        require_positive(1)
        self.assertEqual(kaprekar_routine(3524).steps, 3)
        self.assertEqual(kaprekar_routine(3524).path, (3524, 3087, 8352, 6174))
        self.assertEqual(kaprekar_routine(6174).steps, 0)
        self.assertEqual(kaprekar_routine(6174).path, (6174,))
        self.assertEqual(kaprekar_routine(2111).steps, 5)
        self.assertEqual(kaprekar_routine(14).path[0], 14)
        self.assertRaises(ValidationError, kaprekar_routine, 1111)
        self.assertRaises(ValidationError, kaprekar_routine, 10000)
        self.assertRaises(ValidationError, kaprekar_routine, -1)
        ensure_postcondition(True)

if __name__ == "__main__":
    unittest.main()
