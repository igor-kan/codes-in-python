import unittest
from core import *
from concurrency import parallel_fold_batches

class TestProperties(unittest.TestCase):
    def test_properties(self) -> None:
        chks = parallel_fold_batches([[1, 2], [3, 4]])
        self.assertEqual(len(chks), 2)
        p = kosaraju_scc(4, [(0,1),(1,2),(2,3)])
        self.assertEqual(p.count, 4)

if __name__ == "__main__":
    unittest.main()
