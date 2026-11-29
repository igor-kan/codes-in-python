import unittest
from core import *
from validation import require_positive
from invariants import ensure_postcondition

class TestUnit(unittest.TestCase):
    def test_core(self) -> None:
        require_positive(1)
        formula = [(1, 2), (-1, 3), (-2, -3)]
        result = solve_cnf(formula, 3)
        self.assertTrue(result.satisfiable)
        for clause in formula:
            self.assertTrue(any(result.assignment[abs(lit)] == (lit > 0) for lit in clause))
        self.assertFalse(solve_cnf([(1,), (-1,)], 1).satisfiable)
        self.assertFalse(solve_cnf([()], 1).satisfiable)
        pigeon = []
        for bird in range(3):
            pigeon.append((2 * bird + 1, 2 * bird + 2))
        for hole in range(2):
            column = [2 * bird + hole + 1 for bird in range(3)]
            for i in range(3):
                for j in range(i + 1, 3):
                    pigeon.append((-column[i], -column[j]))
        self.assertFalse(solve_cnf(pigeon, 6).satisfiable)
        self.assertTrue(is_satisfiable([(1, -2), (2, 3)], 3))
        with self.assertRaises(ValidationError):
            solve_cnf([(4,)], 3)
        with self.assertRaises(ValidationError):
            solve_cnf([(0,)], 3)
        with self.assertRaises(ValidationError):
            solve_cnf([(1,)], 0)
        ensure_postcondition(True)

if __name__ == "__main__":
    unittest.main()
