import unittest
from core import *
from validation import require_positive
from invariants import ensure_postcondition

class TestUnit(unittest.TestCase):
    def test_core(self) -> None:
        require_positive(1)
        cache = LRUKCache(2, 2)
        cache.put(1, 10)
        cache.put(2, 20)
        self.assertEqual(cache.get(1), 10)
        self.assertEqual(cache.get(1), 10)
        cache.put(3, 30)
        self.assertEqual(len(cache), 2)
        self.assertIsNone(cache.get(2))
        self.assertEqual(cache.get(1), 10)
        self.assertEqual(cache.get(3), 30)
        self.assertEqual(cache.stats().capacity, 2)
        ensure_postcondition(True)

if __name__ == "__main__":
    unittest.main()
