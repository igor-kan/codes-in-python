import unittest
from core import *
from validation import require_positive
from invariants import ensure_postcondition

class TestUnit(unittest.TestCase):
    def test_core(self) -> None:
        require_positive(1)
        self.assertAlmostEqual(lu_determinant([[1, 2], [3, 4]]), -2.0, places=9)
        self.assertAlmostEqual(lu_determinant([[0, 1], [1, 0]]), -1.0, places=9)
        self.assertAlmostEqual(lu_determinant([[2, 1, 1], [1, 3, 2], [1, 0, 0]]), -1.0, places=9)
        self.assertAlmostEqual(lu_determinant([[1, 0], [0, 1]]), 1.0, places=9)
        self.assertAlmostEqual(lu_determinant([[0, 0], [0, 0]]), 0.0, places=9)
        decomposition = lu_decompose([[4, 3], [6, 3]])
        self.assertEqual(len(decomposition.permutation), 2)
        solution = lu_solve([[2, 1], [1, 3]], [5, 10])
        self.assertAlmostEqual(solution[0], 1.0, places=9)
        self.assertAlmostEqual(solution[1], 3.0, places=9)
        self.assertRaises(ValidationError, lu_determinant, [])
        self.assertRaises(ValidationError, lu_determinant, [[1, 2]])
        self.assertRaises(ValidationError, lu_determinant, [[1, float("nan")], [0, 1]])
        self.assertRaises(ValidationError, lu_solve, [[1, 1], [1, 1]], [1, 2])
        ensure_postcondition(True)

if __name__ == "__main__":
    unittest.main()
