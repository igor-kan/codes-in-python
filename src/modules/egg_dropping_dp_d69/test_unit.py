import unittest
from core import *
from validation import require_positive
from invariants import ensure_postcondition

class TestUnit(unittest.TestCase):
    def test_core(self) -> None:
        require_positive(1)
        self.assertEqual(egg_drop_min_trials(1, 10).trials, 10)
        self.assertEqual(egg_drop_min_trials(2, 10).trials, 4)
        self.assertEqual(egg_drop_min_trials(2, 100).trials, 14)
        self.assertEqual(egg_drop_min_trials(3, 14).trials, 4)
        self.assertEqual(egg_drop_min_trials(5, 0).trials, 0)
        self.assertRaises(ValidationError, egg_drop_min_trials, 0, 5)
        self.assertRaises(ValidationError, egg_drop_min_trials, 2, -1)
        ensure_postcondition(True)

if __name__ == "__main__":
    unittest.main()
