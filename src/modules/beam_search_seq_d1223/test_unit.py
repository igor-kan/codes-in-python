import unittest
from core import *
from validation import require_positive
from invariants import ensure_postcondition

class TestUnit(unittest.TestCase):
    def test_core(self) -> None:
        require_positive(1)
        hyps = beam_search_decode([[-0.1, -2.0], [-1.5, -0.2], [-0.3, -1.0]], 2)
        self.assertEqual(hyps[0].tokens, (0, 1, 0))
        ensure_postcondition(True)

if __name__ == "__main__":
    unittest.main()
