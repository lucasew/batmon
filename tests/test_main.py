"""Unit tests for batmon module."""
import unittest
from unittest.mock import patch, mock_open, MagicMock

from batmon.main import Batmon

class TestBatmon(unittest.TestCase):
    """Test suite for Batmon class."""
    @patch('batmon.main.time')
    @patch('batmon.main.Batmon.read_status')
    @patch('batmon.main.Batmon.read_percentage')
    def test_init_and_next(self, mock_percentage, mock_status, mock_time):
        """Tests initialization and the next() method logic."""
        mock_percentage.return_value = 100
        mock_status.return_value = "Charging"
        mock_time.return_value = 1234567890

        mock_file = MagicMock()

        batmon = Batmon(mock_file, False)

        mock_file.write.assert_called_with("100,Charging,1234567890\n")

        # Test next() when nothing changed
        mock_file.reset_mock()
        result = batmon.next()
        self.assertIsNone(result)
        mock_file.write.assert_not_called()

        # Test next() when percentage changed
        mock_percentage.return_value = 99
        result = batmon.next()
        self.assertEqual(result, (99, "Charging", 1234567890))
        mock_file.write.assert_called_with("99,Charging,1234567890\n")

    @patch('builtins.open', new_callable=mock_open, read_data="95\n")
    def test_read_percentage(self, mock_file):
        """Tests reading capacity from mock file."""
        percentage = Batmon.read_percentage()
        self.assertEqual(percentage, 95)
        mock_file.assert_called_with('/sys/class/power_supply/BAT1/capacity', encoding="utf-8")

    @patch('builtins.open', new_callable=mock_open, read_data="Discharging\n")
    def test_read_status(self, mock_file):
        """Tests reading status from mock file."""
        status = Batmon.read_status()
        self.assertEqual(status, "Discharging")
        mock_file.assert_called_with('/sys/class/power_supply/BAT1/status', encoding="utf-8")
