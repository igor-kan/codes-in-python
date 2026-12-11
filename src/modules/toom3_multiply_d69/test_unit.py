import unittest
from core import *
from validation import require_positive
from invariants import ensure_postcondition

class TestUnit(unittest.TestCase):
    def test_core(self) -> None:
        require_positive(1)
        self.assertEqual(toom3_multiply(0, 12345).product, 0)
        self.assertEqual(toom3_multiply(-12, 34).product, -408)
        self.assertEqual(
            toom3_multiply(123456789, 987654321).product, 123456789 * 987654321
        )
        big_a = (1 << 200) + 12345
        big_b = (1 << 190) + 6789
        self.assertEqual(toom3_multiply(big_a, big_b).product, big_a * big_b)
        self.assertEqual(toom3_multiply(big_a, -big_b).product, -(big_a * big_b))
        self.assertGreaterEqual(toom3_multiply(big_a, big_b).levels, 1)
        ensure_postcondition(True)

if __name__ == "__main__":
    unittest.main()
