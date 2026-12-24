import unittest
from core import *
from validation import require_positive
from invariants import ensure_postcondition

class TestUnit(unittest.TestCase):
    def test_core(self) -> None:
        require_positive(1)
        q = adaptive_simpson(math.sin, 0.0, math.pi)
        self.assertAlmostEqual(q.value, 2.0, places=8)
        ensure_postcondition(True)

if __name__ == "__main__":
    unittest.main()
