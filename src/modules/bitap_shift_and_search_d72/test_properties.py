import unittest
from core import *
from concurrency import parallel_fold_batches

class TestProperties(unittest.TestCase):
    def test_properties(self) -> None:
        chks = parallel_fold_batches([[1, 2], [3, 4]])
        self.assertEqual(len(chks), 2)
        import random
        rng = random.Random(7204)
        alphabet = "abcde"
        for _ in range(80):
            p_len = rng.randrange(1, 6)
            t_len = rng.randrange(0, 20)
            pattern = "".join(rng.choice(alphabet) for _ in range(p_len))
            text = "".join(rng.choice(alphabet) for _ in range(t_len))
            found = bitap_search(pattern, text).positions
            expected = tuple(
                index
                for index in range(len(text) - len(pattern) + 1)
                if text[index:index + len(pattern)] == pattern
            )
            self.assertEqual(found, expected)
            for index in found:
                self.assertEqual(text[index:index + len(pattern)], pattern)

if __name__ == "__main__":
    unittest.main()
