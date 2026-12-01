import unittest
from core import *
from validation import require_positive
from invariants import ensure_postcondition

class TestUnit(unittest.TestCase):
    def test_core(self) -> None:
        require_positive(1)
        st = LazySegmentTree([1, 2, 3, 4, 5])
        self.assertEqual(st.range_sum(0, 5), 15)
        self.assertEqual(st.range_sum(1, 3), 5)
        st.range_add(0, 5, 2)
        self.assertEqual(st.range_sum(0, 5), 25)
        self.assertEqual(st.range_sum(2, 4), 11)
        st.range_add(1, 3, -3)
        self.assertEqual(st.range_sum(0, 5), 19)
        self.assertEqual(st.range_sum(0, 1), 3)
        self.assertEqual(st.stats().n, 5)
        ensure_postcondition(True)

if __name__ == "__main__":
    unittest.main()
