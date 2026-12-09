import unittest
from core import *
from validation import require_positive
from invariants import ensure_postcondition

class TestUnit(unittest.TestCase):
    def test_core(self) -> None:
        require_positive(1)
        horizontal = bresenham_line(0, 0, 4, 0)
        self.assertEqual(horizontal.points, [(0, 0), (1, 0), (2, 0), (3, 0), (4, 0)])
        self.assertEqual(horizontal.steps, 4)
        vertical = bresenham_line(0, 0, 0, 3)
        self.assertEqual(vertical.points, [(0, 0), (0, 1), (0, 2), (0, 3)])
        diagonal = bresenham_line(0, 0, 3, 3)
        self.assertEqual(diagonal.points, [(0, 0), (1, 1), (2, 2), (3, 3)])
        single = bresenham_line(2, 3, 2, 3)
        self.assertEqual(single.points, [(2, 3)])
        self.assertEqual(single.steps, 0)
        reverse = bresenham_line(4, 0, 0, 0)
        self.assertEqual(reverse.points[0], (4, 0))
        self.assertEqual(reverse.points[-1], (0, 0))
        ensure_postcondition(True)

if __name__ == "__main__":
    unittest.main()
