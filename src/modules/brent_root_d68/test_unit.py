import unittest
from core import *
from validation import require_positive
from invariants import ensure_postcondition

class TestUnit(unittest.TestCase):
    def test_core(self) -> None:
        require_positive(1)
        def f(x):
            return x * x - 2.0
        result = brent_root(f, 1.0, 2.0)
        self.assertAlmostEqual(result.root, 2.0 ** 0.5, places=9)
        self.assertGreater(result.iterations, 0)
        exact = brent_root(lambda x: x - 3.0, 3.0, 5.0)
        self.assertAlmostEqual(exact.root, 3.0, places=9)
        inside = brent_root(lambda x: x - 3.0, 1.0, 5.0)
        self.assertAlmostEqual(inside.root, 3.0, places=9)
        self.assertRaises(ValidationError, brent_root, f, 1.0, 1.0)
        self.assertRaises(ValidationError, brent_root, lambda x: x * x + 1.0, -1.0, 1.0)
        ensure_postcondition(True)

if __name__ == "__main__":
    unittest.main()
