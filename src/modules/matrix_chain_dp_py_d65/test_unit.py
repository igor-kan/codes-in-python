import unittest
from core import *
from validation import require_positive
from invariants import ensure_postcondition

class TestUnit(unittest.TestCase):
    def test_core(self) -> None:
        require_positive(1)
        self.assertEqual(matrix_chain_order([10, 20, 30]).cost, 6000)
        self.assertEqual(matrix_chain_order([10, 20, 30, 40]).cost, 18000)
        self.assertEqual(matrix_chain_order([40, 20, 30, 10, 30]).cost, 26000)
        self.assertEqual(matrix_chain_order([5, 10]).cost, 0)
        self.assertEqual(matrix_chain_order_string([10, 20, 30]), "(A0|A1)")
        self.assertRaises(ValidationError, matrix_chain_order, [])
        self.assertRaises(ValidationError, matrix_chain_order, [10, -1])
        self.assertEqual(matrix_chain_order([7, 3, 9]).cost, 189)
        ensure_postcondition(True)

if __name__ == "__main__":
    unittest.main()
