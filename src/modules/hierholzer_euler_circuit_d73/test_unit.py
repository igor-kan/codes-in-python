import unittest
from core import *
from validation import require_positive
from invariants import ensure_postcondition

class TestUnit(unittest.TestCase):
    def test_core(self) -> None:
        require_positive(1)
        triangle = euler_circuit(3, [(0, 1), (1, 2), (2, 0)])
        self.assertTrue(triangle.exists)
        self.assertEqual(triangle.edge_count, 3)
        self.assertEqual(len(triangle.circuit), 4)
        self.assertEqual(triangle.circuit[0], triangle.circuit[-1])
        self.assertEqual(set(triangle.circuit), {0, 1, 2})
        path = euler_circuit(3, [(0, 1), (1, 2)])
        self.assertFalse(path.exists)
        self.assertEqual(path.circuit, ())
        self.assertEqual(path.edge_count, 2)
        disconnected = euler_circuit(4, [(0, 1), (1, 0), (2, 3), (3, 2)])
        self.assertFalse(disconnected.exists)
        parallel = euler_circuit(2, [(0, 1), (0, 1)])
        self.assertTrue(parallel.exists)
        self.assertEqual(len(parallel.circuit), 3)
        self.assertEqual(parallel.circuit[0], parallel.circuit[-1])
        loop = euler_circuit(3, [(2, 2)])
        self.assertTrue(loop.exists)
        self.assertEqual(loop.circuit, (2, 2))
        empty = euler_circuit(4, [])
        self.assertTrue(empty.exists)
        self.assertEqual(empty.circuit, ())
        self.assertEqual(empty.edge_count, 0)
        with_isolated = euler_circuit(4, [(0, 1), (1, 2), (2, 0)])
        self.assertTrue(with_isolated.exists)
        self.assertNotIn(3, with_isolated.circuit)
        self.assertRaises(ValidationError, euler_circuit, 0, [])
        self.assertRaises(ValidationError, euler_circuit, True, [])
        self.assertRaises(ValidationError, euler_circuit, 3, [(0, 3)])
        self.assertRaises(ValidationError, euler_circuit, 3, [(0, 1, 2)])
        self.assertRaises(ValidationError, euler_circuit, 3, [(False, 1)])
        self.assertRaises(ValidationError, euler_circuit, 3, "ab")
        ensure_postcondition(True)

if __name__ == "__main__":
    unittest.main()
