import unittest
from core import *
from validation import require_positive
from invariants import ensure_postcondition

class TestUnit(unittest.TestCase):
    def test_core(self) -> None:
        require_positive(1)
        self.assertEqual(
            bitonic_sort([3, 1, 4, 1, 5, 9, 2, 6]).values,
            [1, 1, 2, 3, 4, 5, 6, 9],
        )
        self.assertEqual(bitonic_sort([]).values, [])
        self.assertEqual(bitonic_sort([5]).values, [5])
        self.assertEqual(bitonic_sort([5, 4, 3, 2, 1]).values, [1, 2, 3, 4, 5])
        self.assertEqual(bitonic_sort([-3, 0, -7, 2]).values, [-7, -3, 0, 2])
        self.assertGreater(bitonic_sort([2, 1]).comparisons, 0)
        ensure_postcondition(True)

if __name__ == "__main__":
    unittest.main()
