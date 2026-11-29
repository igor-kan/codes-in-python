import unittest
from core import *
from concurrency import parallel_fold_batches

class TestProperties(unittest.TestCase):
    def test_properties(self) -> None:
        chks = parallel_fold_batches([[1, 2], [3, 4]])
        self.assertEqual(len(chks), 2)
        import itertools
        import random
        rng = random.Random(31337)
        for _ in range(25):
            clauses = []
            for _ in range(8):
                variables = rng.sample(range(1, 7), 3)
                clauses.append(tuple(var if rng.random() < 0.5 else -var for var in variables))
            result = solve_cnf(clauses, 6)
            brute = None
            for bits in itertools.product((False, True), repeat=6):
                candidate = {index + 1: bits[index] for index in range(6)}
                if all(any(candidate[abs(lit)] == (lit > 0) for lit in clause) for clause in clauses):
                    brute = candidate
                    break
            self.assertEqual(result.satisfiable, brute is not None)
            if result.satisfiable:
                for clause in clauses:
                    self.assertTrue(any(result.assignment[abs(lit)] == (lit > 0) for lit in clause))
        repeated = solve_cnf([(1, 2), (-1, 2), (1, -2)], 2)
        self.assertTrue(repeated.satisfiable)
        self.assertEqual(solve_cnf([(1, 2), (-1, 2), (1, -2)], 2).satisfiable, repeated.satisfiable)

if __name__ == "__main__":
    unittest.main()
