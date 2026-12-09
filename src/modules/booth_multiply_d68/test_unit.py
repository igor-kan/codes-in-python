import unittest
from core import *
from validation import require_positive
from invariants import ensure_postcondition

class TestUnit(unittest.TestCase):
    def test_core(self) -> None:
        require_positive(1)
        self.assertEqual(booth_multiply(5, 3).product, 15)
        self.assertEqual(booth_multiply(5, -3).product, -15)
        self.assertEqual(booth_multiply(-4, -6).product, 24)
        self.assertEqual(booth_multiply(0, 7).product, 0)
        self.assertEqual(booth_multiply(13, 0).product, 0)
        self.assertEqual(booth_multiply(-7, 9).product, -63)
        self.assertEqual(booth_multiply(255, 255).product, 65025)
        self.assertGreaterEqual(booth_multiply(3, 3).steps, 1)
        ensure_postcondition(True)

if __name__ == "__main__":
    unittest.main()
