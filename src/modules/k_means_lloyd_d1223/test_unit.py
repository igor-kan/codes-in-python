import unittest
from core import *
from validation import require_positive
from invariants import ensure_postcondition

class TestUnit(unittest.TestCase):
    def test_core(self) -> None:
        require_positive(1)
        pts = [(0.0, 0.0), (0.2, 0.1), (10.0, 10.0), (10.2, 9.8)]
        cm = kmeans_lloyd(pts, 2)
        self.assertEqual(cm.labels[0], cm.labels[1])
        self.assertNotEqual(cm.labels[0], cm.labels[2])
        ensure_postcondition(True)

if __name__ == "__main__":
    unittest.main()
