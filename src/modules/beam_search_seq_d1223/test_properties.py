import unittest
from core import *
from concurrency import parallel_fold_batches

class TestProperties(unittest.TestCase):
    def test_properties(self) -> None:
        chks = parallel_fold_batches([[1, 2], [3, 4]])
        self.assertEqual(len(chks), 2)
        hyps = beam_search_decode([[-0.2, -0.5, -1.0], [-0.1, -0.4, -2.0]], 3)
        self.assertEqual(len(hyps), 3)
        self.assertGreaterEqual(hyps[0].score, hyps[1].score)

if __name__ == "__main__":
    unittest.main()
