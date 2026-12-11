import unittest
from core import *
from validation import require_positive
from invariants import ensure_postcondition

class TestUnit(unittest.TestCase):
    def test_core(self) -> None:
        require_positive(1)
        square = [(0.0, 0.0), (4.0, 0.0), (4.0, 4.0), (0.0, 4.0)]
        self.assertEqual(winding_number((2.0, 2.0), square).winding, 1)
        self.assertTrue(winding_number((2.0, 2.0), square).inside)
        self.assertEqual(winding_number((5.0, 2.0), square).winding, 0)
        self.assertFalse(winding_number((5.0, 2.0), square).inside)
        reversed_square = list(reversed(square))
        self.assertEqual(winding_number((2.0, 2.0), reversed_square).winding, -1)
        self.assertTrue(winding_number((2.0, 2.0), reversed_square).inside)
        ell = [(0, 0), (4, 0), (4, 1), (1, 1), (1, 4), (0, 4)]
        self.assertTrue(winding_number((0.5, 0.5), ell).inside)
        self.assertFalse(winding_number((3.0, 3.0), ell).inside)
        self.assertRaises(ValidationError, winding_number, (0.0, 0.0), [(0.0, 0.0), (1.0, 1.0)])
        ensure_postcondition(True)

if __name__ == "__main__":
    unittest.main()
