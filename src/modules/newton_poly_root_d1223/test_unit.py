import unittest
from core import *
from validation import require_positive
from invariants import ensure_postcondition

class TestUnit(unittest.TestCase):
    def test_core(self) -> None:
        require_positive(1)
        r = newton_poly_root([1.0, 0.0, -2.0], 1.5)
        self.assertAlmostEqual(r.x, math.sqrt(2.0), places=10)
        ensure_postcondition(True)

if __name__ == "__main__":
    unittest.main()
