import unittest
from core import *
from validation import require_positive
from invariants import ensure_postcondition

class TestUnit(unittest.TestCase):
    def test_core(self) -> None:
        require_positive(1)
        res = poly_convolve([1, 2, 3], [4, 5])
        self.assertEqual(res.coeffs, (4, 13, 22, 15))
        ensure_postcondition(True)

if __name__ == "__main__":
    unittest.main()
