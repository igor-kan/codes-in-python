import unittest
from core import *
from validation import require_positive
from invariants import ensure_postcondition

class TestUnit(unittest.TestCase):
    def test_core(self) -> None:
        require_positive(1)
        fw = Fenwick2D(3, 4)
        fw.set(0, 0, 5)
        fw.set(1, 2, 7)
        fw.set(2, 3, 2)
        self.assertEqual(fw.point(0, 0), 5)
        self.assertEqual(fw.rect(0, 0, 3, 4), 14)
        self.assertEqual(fw.rect(1, 0, 2, 3), 7)
        fw.update(1, 2, 3)
        self.assertEqual(fw.point(1, 2), 10)
        self.assertEqual(fw.rect(0, 0, 2, 3), 15)
        self.assertRaises(ValidationError, fw.update, 5, 0, 1)
        self.assertEqual(fw.stats().rows, 3)
        ensure_postcondition(True)

if __name__ == "__main__":
    unittest.main()
