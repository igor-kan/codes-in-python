import unittest
from core import *
from validation import require_positive
from invariants import ensure_postcondition

class TestUnit(unittest.TestCase):
    def test_core(self) -> None:
        require_positive(1)
        self.assertTrue(mitm_subset_sum([3, 34, 4, 12, 5, 2], 9).found)
        self.assertTrue(mitm_subset_sum([3, 34, 4, 12, 5, 2], 0).found)
        self.assertTrue(mitm_subset_sum([3, 34, 4, 12, 5, 2], 60).found)
        result = mitm_subset_sum([3, 34, 4, 12, 5, 2], 30)
        self.assertFalse(result.found)
        self.assertEqual(result.closest, 26)
        self.assertTrue(mitm_subset_sum([-2, -3, 5], -5).found)
        self.assertEqual(mitm_subset_sum([], 0).closest, 0)
        self.assertEqual(len(half_sums([1, 2, 3, 4])), 16)
        ensure_postcondition(True)

if __name__ == "__main__":
    unittest.main()
