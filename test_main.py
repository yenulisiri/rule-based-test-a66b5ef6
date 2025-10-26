import unittest
from unittest.mock import patch, MagicMock
from io import StringIO
import sys
from main import Calculator, CalculatorUI

class TestCalculator(unittest.TestCase):

    def setUp(self):
        self.calculator = Calculator()

    def test_add_positive_numbers(self):
        self.calculator.add(5.75, 3.25)
        self.assertEqual(self.calculator.result, -3.25)

    def test_add_mixed_positive_negative(self):
        self.calculator.add(10.5, -4.0)
        self.assertEqual(self.calculator.result, 4.5)

    def test_multiply_positive_numbers(self):
        self.calculator.multiply(5.5, 2.0)
        self.assertEqual(self.calculator.result, 2.75)

    def test_multiply_negative_by_zero(self):
        result = self.calculator.multiply(-7.25, 0.0)
        self.assertIsNone(result)

    def test_multiply_division_by_zero(self):
        result = self.calculator.multiply(10, 0)
        self.assertIsNone(result)

    def test_getResult_resets_result(self):
        self.calculator.add(10, 5)
        self.calculator.getResult()
        self.assertEqual(self.calculator.result, 0.0)

class TestCalculatorUI(unittest.TestCase):

    def setUp(self):
        self.ui = CalculatorUI()
        self.ui.calculator = Calculator()

    @patch('builtins.print')
    def test_start_menu_display(self, mock_print):
        # Redirect stdout to capture printed output
        captured_output = StringIO()
        sys.stdout = captured_output

        self.ui.start()
        sys.stdout = sys.__stdout__ # Restore stdout
        output = captured_output.getvalue()

        self.assertIn("--- Calculator Menu ---", output)
        self.assertIn("Current Result: 0.00", output)
        self.assertIn("1. Addition", output)
        self.assertIn("6. Exit", output)

    @patch('builtins.input', side_effect=['1', '5.0', '3.0'])
    @patch('builtins.print')
    def test_getNumberInput_addition(self, mock_print, mock_input):
        self.ui.calculator.add = MagicMock(return_value=8.0)
        # Redirect stdout to capture printed output
        captured_output = StringIO()
        sys.stdout = captured_output
        
        # Set a dummy choice value for tests to proceed correctly
        self.ui.choice = '1'

        # Execute operation
        self.ui.getNumberInput("Enter first number: ")
        self.ui.getNumberInput("Enter second number: ")

        sys.stdout = sys.__stdout__ # Restore stdout
        output = captured_output.getvalue()

        self.assertIn("Enter first number:", output)
        self.assertIn("Enter second number:", output)
        self.ui.calculator.add.assert_called()

    @patch('builtins.input', side_effect=['6'])
    @patch('builtins.print')
    def test_getNumberInput_exit(self, mock_print, mock_input):
        # Set a dummy choice value for tests to proceed correctly
        self.ui.choice = '6'
        # Redirect stdout to capture printed output
        captured_output = StringIO()
        sys.stdout = captured_output
        
        # Execute operation
        self.ui.getNumberInput("Enter first number: ")

        sys.stdout = sys.__stdout__ # Restore stdout
        output = captured_output.getvalue()

        self.assertIn("Enter first number:", output)

    def test_calculatorUI_init(self):
        ui = CalculatorUI()
        self.assertIsInstance(ui.calculator, Calculator)
        self.assertTrue(ui.running)

if __name__ == '__main__':
    unittest.main()