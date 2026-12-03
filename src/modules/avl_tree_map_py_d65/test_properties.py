import unittest
from core import *
from concurrency import parallel_fold_batches

class TestProperties(unittest.TestCase):
    def test_properties(self) -> None:
        chks = parallel_fold_batches([[1, 2], [3, 4]])
        self.assertEqual(len(chks), 2)
        import random
        rng = random.Random(6501)
        tree = AVLMap()
        model = {}
        for _ in range(400):
            key = rng.randrange(0, 80)
            if rng.randrange(0, 2) == 0:
                value = rng.randrange(-100, 100)
                self.assertEqual(tree.put(key, value), key not in model)
                model[key] = value
            else:
                self.assertEqual(tree.contains(key), key in model)
                self.assertEqual(tree.get(key), model.get(key))
        self.assertEqual(tree.keys(), sorted(model))
        self.assertEqual(len(tree), len(model))
        def check(node):
            if node is None:
                return 0
            left_h = check(node.left)
            right_h = check(node.right)
            self.assertLessEqual(abs(left_h - right_h), 1)
            self.assertEqual(node.height, max(left_h, right_h) + 1)
            return node.height
        check(tree.root)

if __name__ == "__main__":
    unittest.main()
