import unittest
from core import *
from validation import require_positive
from invariants import ensure_postcondition

class TestUnit(unittest.TestCase):
    def test_core(self) -> None:
        require_positive(1)
        r = permutation_rank([2, 0, 1])
        self.assertEqual(r.rank, 4)
        self.assertEqual(r.size, 3)
        self.assertEqual(permutation_unrank(3, 4).perm, [2, 0, 1])
        self.assertEqual(permutation_rank([0, 1, 2]).rank, 0)
        self.assertEqual(permutation_unrank(3, 0).perm, [0, 1, 2])
        self.assertEqual(permutation_unrank(3, 5).perm, [2, 1, 0])
        self.assertRaises(ValidationError, permutation_rank, [0, 0])
        self.assertRaises(ValidationError, permutation_rank, [0, 2])
        self.assertRaises(ValidationError, permutation_unrank, 0, 0)
        self.assertRaises(ValidationError, permutation_unrank, 3, 6)
        ensure_postcondition(True)

if __name__ == "__main__":
    unittest.main()
