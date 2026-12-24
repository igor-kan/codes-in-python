import unittest
from core import *
from concurrency import parallel_fold_batches

class TestProperties(unittest.TestCase):
    def test_properties(self) -> None:
        chks = parallel_fold_batches([[1, 2], [3, 4]])
        self.assertEqual(len(chks), 2)
        r = dijkstra_route(3, 0, 2, [(0,1,5)])
        self.assertTrue(math.isinf(r.distance))
        self.assertEqual(r.path, ())

if __name__ == "__main__":
    unittest.main()
