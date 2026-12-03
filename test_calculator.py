import unittest

from calculator import add, divide, parse_finite_float, subtract


class CalculatorTests(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(2, 3), 5)
        self.assertEqual(add(-2.5, 1.5), -1)

    def test_subtract(self):
        self.assertEqual(subtract(7, 4), 3)
        self.assertEqual(subtract(-2.5, 1.5), -4)

    def test_divide(self):
        self.assertEqual(divide(8, 2), 4)
        self.assertEqual(divide(-7.5, 2.5), -3)

    def test_divide_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            divide(10, 0)

    def test_parse_finite_float_rejects_nan(self):
        with self.assertRaises(ValueError):
            parse_finite_float("nan")

    def test_parse_finite_float_rejects_infinity(self):
        with self.assertRaises(ValueError):
            parse_finite_float("inf")


if __name__ == "__main__":
    unittest.main()
