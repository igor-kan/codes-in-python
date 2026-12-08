import unittest
from core import *
from validation import require_positive
from invariants import ensure_postcondition

class TestUnit(unittest.TestCase):
    def test_core(self) -> None:
        require_positive(1)
        step = next_permutation([1, 2, 3])
        self.assertEqual(step.values, [1, 3, 2])
        self.assertFalse(step.is_last)
        last = next_permutation([3, 2, 1])
        self.assertTrue(last.is_last)
        self.assertEqual(last.values, [1, 2, 3])
        self.assertEqual(next_permutation([2, 1, 1]).values, [1, 1, 2])
        self.assertEqual(kth_permutation(4, 0), [0, 1, 2, 3])
        self.assertEqual(kth_permutation(4, 23), [3, 2, 1, 0])
        self.assertEqual(kth_permutation(3, 3), [1, 2, 0])
        self.assertEqual(permutation_rank([1, 2, 0]), 3)
        self.assertEqual(permutation_rank([4, 3, 2, 1]), 23)
        self.assertRaises(ValidationError, kth_permutation, 3, 6)
        self.assertRaises(ValidationError, permutation_rank, [1, 1, 2])
        ensure_postcondition(True)

if __name__ == "__main__":
    unittest.main()
