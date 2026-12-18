import unittest
from core import *
from concurrency import parallel_fold_batches

class TestProperties(unittest.TestCase):
    def test_properties(self) -> None:
        chks = parallel_fold_batches([[1, 2], [3, 4]])
        self.assertEqual(len(chks), 2)
        import random
        rng = random.Random(7102)
        for _ in range(80):
            length = rng.randrange(1, 15)
            payload = "".join(str(rng.randrange(10)) for _ in range(length))
            check = verhoeff_check_digit(payload)
            self.assertGreaterEqual(check, 0)
            self.assertLessEqual(check, 9)
            result = verhoeff_validate(payload + str(check))
            self.assertTrue(result.valid)
            self.assertEqual(result.expected_check_digit, check)
            self.assertEqual(result.length, length + 1)
            wrong = (check + rng.randrange(1, 10)) % 10
            self.assertFalse(verhoeff_validate(payload + str(wrong)).valid)

if __name__ == "__main__":
    unittest.main()
