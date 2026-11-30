import unittest
from core import *
from validation import require_positive
from invariants import ensure_postcondition

class TestUnit(unittest.TestCase):
    def test_core(self) -> None:
        require_positive(1)
        q = CalendarQueue(4)
        self.assertIsNone(q.pop())
        self.assertIsNone(q.peek_time())
        self.assertFalse(q)
        for stamp, item in [(5, "a"), (3, "b"), (9, "c"), (3, "d"), (1, "e")]:
            q.add(stamp, item)
        self.assertEqual(len(q), 5)
        self.assertEqual(q.peek_time(), 1)
        self.assertTrue(q)
        self.assertEqual(q.pop(), (1, "e"))
        self.assertEqual(q.pop(), (3, "b"))
        self.assertEqual(q.pop(), (3, "d"))
        self.assertEqual(q.pop(), (5, "a"))
        self.assertEqual(q.pop(), (9, "c"))
        self.assertIsNone(q.pop())
        self.assertRaises(ValidationError, q.add, -1, "bad")
        self.assertRaises(ValidationError, q.add, 1.5, "bad")
        self.assertRaises(ValidationError, CalendarQueue, 0)
        big = CalendarQueue(2)
        for i in range(200):
            big.add(i * 3, i)
        self.assertEqual(len(big), 200)
        stats = big.stats()
        self.assertGreaterEqual(stats.buckets, 2)
        self.assertGreaterEqual(stats.width, 1)
        self.assertEqual(stats.size, 200)
        previous = -1
        for _ in range(200):
            item = big.pop()
            self.assertIsNotNone(item)
            stamp, value = item
            self.assertGreaterEqual(stamp, previous)
            previous = stamp
            self.assertEqual(value * 3, stamp)
        ensure_postcondition(True)

if __name__ == "__main__":
    unittest.main()
