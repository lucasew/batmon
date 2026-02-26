"""Tests for BatteryReader."""
import unittest
from unittest.mock import patch, mock_open
from batmon.reader import BatteryReader

class TestBatteryReader(unittest.TestCase):
    """Test suite for BatteryReader."""

    @patch('builtins.open', new_callable=mock_open, read_data="50")
    def test_read_percentage(self, mock_file):
        """Test reading percentage."""
        reader = BatteryReader()
        self.assertEqual(reader.read_percentage(), 50)
        # Verify the path
        mock_file.assert_called_with('/sys/class/power_supply/BAT1/capacity', 'r', encoding='utf-8')

    @patch('builtins.open', new_callable=mock_open, read_data="Charging\n")
    def test_read_status(self, mock_file):
        """Test reading status."""
        reader = BatteryReader()
        self.assertEqual(reader.read_status(), "Charging")
        mock_file.assert_called_with('/sys/class/power_supply/BAT1/status', 'r', encoding='utf-8')
