import unittest
from core import *
from validation import require_positive
from invariants import ensure_postcondition

class TestUnit(unittest.TestCase):
    def test_core(self) -> None:
        require_positive(1)
        men = [[0, 1], [1, 0]]
        women = [[1, 0], [0, 1]]
        result = stable_marriage(men, women)
        self.assertEqual(result.pairs, [(0, 0), (1, 1)])
        self.assertEqual(result.unmatched, 0)
        self.assertFalse(has_blocking_pair(men, women, result.pairs))
        men2 = [[0, 1], [0, 1]]
        women2 = [[1, 0], [0, 1]]
        result2 = stable_marriage(men2, women2)
        self.assertEqual(result2.pairs, [(0, 1), (1, 0)])
        self.assertFalse(has_blocking_pair(men2, women2, result2.pairs))
        self.assertEqual(stable_marriage([], []).pairs, [])
        self.assertRaises(ValidationError, stable_marriage, [[0, 0]], [[0, 0]])
        self.assertRaises(ValidationError, stable_marriage, [[0]], [[0], [0]])
        ensure_postcondition(True)

if __name__ == "__main__":
    unittest.main()
