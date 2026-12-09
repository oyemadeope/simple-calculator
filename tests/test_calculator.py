import unittest
from unittest.mock import patch

from calculator import calculator


class TestCalculator(unittest.TestCase):
    @patch("builtins.input", return_value="+")
    def test_addition(self, _mock_input):
        self.assertEqual(calculator(10, 5), 15)

    @patch("builtins.input", return_value="-")
    def test_subtraction(self, _mock_input):
        self.assertEqual(calculator(10, 5), 5)

    @patch("builtins.input", return_value="*")
    def test_multiplication(self, _mock_input):
        self.assertEqual(calculator(10, 5), 50)

    @patch("builtins.input", return_value="/")
    def test_division(self, _mock_input):
        self.assertEqual(calculator(10, 5), 2)

    @patch("builtins.input", return_value="/")
    def test_division_by_zero(self, _mock_input):
        with self.assertRaisesRegex(ValueError, "Cannot divide by zero"):
            calculator(10, 0)

    @patch("builtins.input", return_value="%")
    def test_invalid_operator(self, _mock_input):
        with self.assertRaisesRegex(ValueError, "Invalid operator"):
            calculator(10, 5)


if __name__ == "__main__":
    unittest.main()
