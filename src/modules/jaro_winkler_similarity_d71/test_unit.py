import unittest
from core import *
from validation import require_positive
from invariants import ensure_postcondition

class TestUnit(unittest.TestCase):
    def test_core(self) -> None:
        require_positive(1)
        self.assertAlmostEqual(jaro_similarity("MARTHA", "MARHTA"), 0.944444, places=4)
        self.assertAlmostEqual(jaro_winkler_similarity("MARTHA", "MARHTA"), 0.961111, places=4)
        self.assertAlmostEqual(jaro_similarity("DWAYNE", "DUANE"), 0.822222, places=4)
        self.assertAlmostEqual(jaro_winkler_similarity("DWAYNE", "DUANE"), 0.84, places=4)
        self.assertAlmostEqual(jaro_similarity("DIXON", "DICKSONX"), 0.766667, places=4)
        self.assertAlmostEqual(jaro_winkler_similarity("DIXON", "DICKSONX"), 0.813333, places=4)
        summary = jaro_winkler_summary("MARTHA", "MARHTA")
        self.assertAlmostEqual(summary.jaro, 0.944444, places=4)
        self.assertAlmostEqual(summary.winkler, 0.961111, places=4)
        self.assertEqual(summary.prefix, 3)
        self.assertEqual(jaro_similarity("", ""), 1.0)
        self.assertEqual(jaro_similarity("abc", ""), 0.0)
        self.assertEqual(jaro_winkler_similarity("abc", "xyz"), 0.0)
        self.assertEqual(jaro_winkler_similarity("test", "test"), 1.0)
        ensure_postcondition(True)

if __name__ == "__main__":
    unittest.main()
