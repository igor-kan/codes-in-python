import unittest
from core import *
from validation import require_positive
from invariants import ensure_postcondition

class TestUnit(unittest.TestCase):
    def test_core(self) -> None:
        require_positive(1)
        trie = DoubleArrayTrie()
        words = ["", "a", "ab", "abc", "bat", "bath", "bats", "cat"]
        for word in words:
            self.assertTrue(trie.insert(word))
        self.assertFalse(trie.insert("abc"))
        self.assertEqual(len(trie), len(words))
        for word in words:
            self.assertTrue(trie.contains(word))
            self.assertTrue(trie.starts_with(word))
        self.assertTrue(trie.starts_with("ba"))
        self.assertFalse(trie.contains("ba"))
        self.assertFalse(trie.contains("bathroom"))
        self.assertEqual(trie.longest_prefix("bathing"), 4)
        self.assertEqual(trie.longest_prefix("batch"), 3)
        self.assertEqual(trie.longest_prefix("zzz"), 0)
        self.assertEqual(trie.longest_prefix("bath"), 4)
        self.assertFalse(trie.contains(None))
        self.assertRaises(ValidationError, trie.insert, 5)
        stats = trie.stats()
        self.assertEqual(stats.words, len(words))
        self.assertGreaterEqual(stats.states, 1)
        self.assertEqual(stats.slots, stats.states)
        ensure_postcondition(True)

if __name__ == "__main__":
    unittest.main()
