import sys
from pathlib import Path
import pytest
from unittest.mock import MagicMock, patch
import tkinter

# PATH SETUP
REPO_ROOT = Path(__file__).parent.parent.parent / "Calculator"
PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent / "Calculator"
sys.path.insert(0, str(PROJECT_ROOT))

# NOW ADD PROJECT-SPECIFIC IMPORTS
from calculator import Calculator
import tkinter

class TestCalculator:
    def test_init(self):
        calc = Calculator()
        assert isinstance(calc, Calculator)

    def test_run(self):
        with patch("tkinter.Tk") as mock_tk:
            calc = Calculator()
            calc.run()
            mock_tk.mainloop.assert_called()

    def test_evaluate_success(self):
        with patch("tkinter.Tk") as mock_tk:
            calc = Calculator()
            result = calc.evaluate("2 + 2")
            assert result == "4"

    def test_evaluate_error(self):
        with patch("tkinter.Tk") as mock_tk:
            calc = Calculator()
            result = calc.evaluate("1 / 0")
            assert result == "Error"

    def test_clear(self):
        with patch("tkinter.Tk") as mock_tk:
            calc = Calculator()
            calc.current_expression = "1 + 1"
            calc.total_expression = "2 + 2"
            calc.clear()
            assert calc.current_expression == ""
            assert calc.total_expression == ""

    def test_square(self):
        with patch("tkinter.Tk") as mock_tk:
            calc = Calculator()
            calc.current_expression = "5"
            calc.square()
            assert calc.current_expression == "25"

    def test_sqrt(self):
        with patch("tkinter.Tk") as mock_tk:
            calc = Calculator()
            calc.current_expression = "9"
            calc.sqrt()
            assert calc.current_expression == "3.0"

    def test_update_total_label(self):
        with patch("tkinter.Tk") as mock_tk:
            calc = Calculator()
            calc.total_expression = "2 + 2"
            calc.update_total_label()
            assert calc.total_label.config == MagicMock()

    def test_update_label(self):
        with patch("tkinter.Tk") as mock_tk:
            calc = Calculator()
            calc.current_expression = "1234567890123456"
            calc.update_label()
            assert calc.label.config == MagicMock()