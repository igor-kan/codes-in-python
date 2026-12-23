import unittest
from core import *
from validation import require_positive
from invariants import ensure_postcondition

class TestUnit(unittest.TestCase):
    def test_core(self) -> None:
        require_positive(1)
        res = crt_solve([Congruence(2, 3), Congruence(3, 5), Congruence(2, 7)])
        self.assertEqual(res, Congruence(23, 105))
        ensure_postcondition(True)

if __name__ == "__main__":
    unittest.main()
