import unittest
from core import *
from validation import require_positive
from invariants import ensure_postcondition

class TestUnit(unittest.TestCase):
    def test_core(self) -> None:
        require_positive(1)
        square = shoelace_area([(0, 0), (1, 0), (1, 1), (0, 1)])
        self.assertEqual(square.area2, 2)
        self.assertEqual(square.orientation, 1)
        triangle = shoelace_area([(0, 0), (4, 0), (0, 3)])
        self.assertEqual(triangle.area2, 12)
        self.assertEqual(triangle.orientation, 1)
        flipped = shoelace_area([(0, 0), (0, 3), (4, 0)])
        self.assertEqual(flipped.area2, 12)
        self.assertEqual(flipped.orientation, -1)
        collinear = shoelace_area([(0, 0), (1, 1), (2, 2)])
        self.assertEqual(collinear.area2, 0)
        self.assertEqual(collinear.orientation, 0)
        self.assertRaises(ValidationError, shoelace_area, [(0, 0), (1, 1)])
        ensure_postcondition(True)

if __name__ == "__main__":
    unittest.main()
