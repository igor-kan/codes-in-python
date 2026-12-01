import unittest
from core import *
from concurrency import parallel_fold_batches

class TestProperties(unittest.TestCase):
    def test_properties(self) -> None:
        chks = parallel_fold_batches([[1, 2], [3, 4]])
        self.assertEqual(len(chks), 2)
        import random
        rng = random.Random(777)
        base = [rng.randrange(-20, 20) for _ in range(48)]
        st = LazySegmentTree(base)
        model = list(base)
        for _ in range(300):
            lo = rng.randrange(0, 48)
            hi = rng.randrange(lo + 1, 49)
            if rng.randrange(0, 2) == 0:
                delta = rng.randrange(-5, 6)
                st.range_add(lo, hi, delta)
                for i in range(lo, hi):
                    model[i] += delta
            else:
                self.assertEqual(st.range_sum(lo, hi), sum(model[lo:hi]))
        self.assertEqual(st.range_sum(0, 48), sum(model))

if __name__ == "__main__":
    unittest.main()
