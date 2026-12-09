import unittest
from core import *
from validation import require_positive
from invariants import ensure_postcondition

class TestUnit(unittest.TestCase):
    def test_core(self) -> None:
        require_positive(1)
        matrix = [[4.0, 1.0, 0.0], [1.0, 3.0, 1.0], [0.0, 1.0, 2.0]]
        rhs = [6.0, 10.0, 8.0]
        result = sor_solve(matrix, rhs, 1.0, 1e-12, 500)
        self.assertAlmostEqual(result.solution[0], 1.0, places=6)
        self.assertAlmostEqual(result.solution[1], 2.0, places=6)
        self.assertAlmostEqual(result.solution[2], 3.0, places=6)
        self.assertLess(result.residual, 1e-9)
        self.assertGreater(result.iterations, 0)
        self.assertRaises(ValidationError, sor_solve, [[0.0]], [1.0])
        self.assertRaises(ValidationError, sor_solve, [[1.0, 2.0]], [1.0])
        self.assertRaises(ValidationError, sor_solve, [[2.0]], [1.0], 2.5)
        ensure_postcondition(True)

if __name__ == "__main__":
    unittest.main()
