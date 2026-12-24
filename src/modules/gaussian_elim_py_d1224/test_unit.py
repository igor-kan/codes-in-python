import unittest
from core import *
from validation import require_positive
from invariants import ensure_postcondition

class TestUnit(unittest.TestCase):
    def test_core(self) -> None:
        require_positive(1)
        sol = solve_linear_pp([[0.0, 2.0, 1.0], [1.0, -2.0, -3.0], [-1.0, 1.0, 2.0]], [-8.0, 0.0, 3.0])
        self.assertLess(sol.max_resid, 1e-10)
        self.assertAlmostEqual(sol.x[0], -4.0, places=8)
        ensure_postcondition(True)

if __name__ == "__main__":
    unittest.main()
