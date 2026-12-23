import unittest
from core import *
from validation import require_positive
from invariants import ensure_postcondition

class TestUnit(unittest.TestCase):
    def test_core(self) -> None:
        require_positive(1)
        sp = fit_natural_spline([0.0, 1.0, 2.0, 3.0], [1.0, 3.0, 5.0, 7.0])
        self.assertAlmostEqual(eval_spline(sp, 1.5), 4.0, places=9)
        ensure_postcondition(True)

if __name__ == "__main__":
    unittest.main()
