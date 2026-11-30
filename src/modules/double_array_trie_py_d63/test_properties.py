import unittest
from core import *
from concurrency import parallel_fold_batches

class TestProperties(unittest.TestCase):
    def test_properties(self) -> None:
        chks = parallel_fold_batches([[1, 2], [3, 4]])
        self.assertEqual(len(chks), 2)
        import random
        rng = random.Random(4242)
        words = set()
        while len(words) < 120:
            length = rng.randrange(0, 7)
            words.add("".join(chr(97 + rng.randrange(0, 4)) for _ in range(length)))
        trie = DoubleArrayTrie()
        for word in words:
            trie.insert(word)
        self.assertEqual(len(trie), len(words))
        for word in words:
            self.assertTrue(trie.contains(word))
            self.assertTrue(trie.starts_with(word))
            self.assertEqual(trie.longest_prefix(word), len(word) if word else 0)
        for _ in range(200):
            length = rng.randrange(0, 7)
            probe = "".join(chr(97 + rng.randrange(0, 4)) for _ in range(length))
            self.assertEqual(trie.contains(probe), probe in words)
            expected = 0
            for word in words:
                if probe.startswith(word):
                    expected = max(expected, len(word))
            self.assertEqual(trie.longest_prefix(probe), expected)
            self.assertEqual(trie.starts_with(probe), any(word.startswith(probe) for word in words))
        other = DoubleArrayTrie()
        for word in sorted(words, reverse=True):
            other.insert(word)
        for _ in range(100):
            probe = "".join(chr(97 + rng.randrange(0, 4)) for _ in range(rng.randrange(0, 7)))
            self.assertEqual(trie.contains(probe), other.contains(probe))
            self.assertEqual(trie.longest_prefix(probe), other.longest_prefix(probe))
        self.assertGreater(other.stats().states, 1)

if __name__ == "__main__":
    unittest.main()
