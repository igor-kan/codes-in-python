import unittest
from core import *
from validation import require_positive
from invariants import ensure_postcondition

class TestUnit(unittest.TestCase):
    def test_core(self) -> None:
        require_positive(1)
        first = borwein_pi(1)
        self.assertAlmostEqual(first.pi, math.pi, places=6)
        third = borwein_pi(3)
        self.assertAlmostEqual(third.pi, math.pi, places=14)
        self.assertEqual(third.iterations, 3)
        self.assertLess(third.error, 1e-13)
        self.assertAlmostEqual(third.error, abs(third.pi - math.pi), places=15)
        self.assertRaises(ValidationError, borwein_pi, 0)
        self.assertRaises(ValidationError, borwein_pi, -2)
        ensure_postcondition(True)

if __name__ == "__main__":
    unittest.main()
