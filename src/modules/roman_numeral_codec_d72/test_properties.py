import unittest
from core import *
from concurrency import parallel_fold_batches

class TestProperties(unittest.TestCase):
    def test_properties(self) -> None:
        chks = parallel_fold_batches([[1, 2], [3, 4]])
        self.assertEqual(len(chks), 2)
        import random
        rng = random.Random(7203)
        valid_symbols = set("IVXLCDM")
        for _ in range(100):
            number = rng.randrange(1, 4000)
            numeral = roman_encode(number)
            self.assertEqual(roman_decode(numeral), number)
            self.assertEqual(roman_encode(roman_decode(numeral)), numeral)
            self.assertTrue(set(numeral) <= valid_symbols)
            summary = roman_roundtrip(number)
            self.assertEqual(summary.numeral, numeral)
            self.assertEqual(summary.symbols, len(numeral))

if __name__ == "__main__":
    unittest.main()
