import unittest
from core import *
from validation import require_positive
from invariants import ensure_postcondition

class TestUnit(unittest.TestCase):
    def test_core(self) -> None:
        require_positive(1)
        p = kosaraju_scc(5, [(0,1),(1,2),(2,0),(1,3),(3,4),(4,3)])
        self.assertEqual(p.count, 2)
        self.assertEqual(p.comp_id[0], p.comp_id[2])
        ensure_postcondition(True)

if __name__ == "__main__":
    unittest.main()
