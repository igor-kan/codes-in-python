import unittest
from core import *
from validation import require_positive
from invariants import ensure_postcondition

class TestUnit(unittest.TestCase):
    def test_core(self) -> None:
        require_positive(1)
        cache = SegmentedLruCache(4, 0.5)
        self.assertEqual(cache.protected_cap, 2)
        cache.put("a", 1)
        cache.put("b", 2)
        self.assertEqual(cache.get("a"), 1)
        self.assertEqual(cache.get("b"), 2)
        cache.put("c", 3)
        cache.put("d", 4)
        cache.put("e", 5)
        self.assertNotIn("c", cache)
        self.assertIn("d", cache)
        self.assertIn("e", cache)
        self.assertIsNone(cache.get("missing"))
        self.assertEqual(len(cache), 4)
        stats = cache.stats()
        self.assertEqual(stats.protected, 2)
        self.assertEqual(stats.probation, 2)
        self.assertEqual(stats.hits, 2)
        self.assertEqual(stats.misses, 1)
        cache.put("a", 10)
        self.assertEqual(cache.get("a"), 10)
        with self.assertRaises(ValidationError):
            SegmentedLruCache(0)
        with self.assertRaises(ValidationError):
            SegmentedLruCache(4, 1.0)
        with self.assertRaises(ValidationError):
            SegmentedLruCache(4, 0.0)
        ensure_postcondition(True)

if __name__ == "__main__":
    unittest.main()
