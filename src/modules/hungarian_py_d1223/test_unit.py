import unittest
from core import *
from validation import require_positive
from invariants import ensure_postcondition

class TestUnit(unittest.TestCase):
    def test_core(self) -> None:
        require_positive(1)
        res = hungarian_solve([[9, 2, 7], [6, 4, 3], [5, 8, 1]])
        self.assertEqual(res.min_cost, 9)
        ensure_postcondition(True)

if __name__ == "__main__":
    unittest.main()
