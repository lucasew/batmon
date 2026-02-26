"""Tests for BatteryMonitor."""
import unittest
from unittest.mock import Mock
from batmon.monitor import BatteryMonitor
from batmon.reader import BatteryReader
from batmon.writer import LogWriter

class TestBatteryMonitor(unittest.TestCase):
    """Test suite for BatteryMonitor."""

    def test_process_logic(self):
        """Test the process loop logic."""
        reader = Mock(spec=BatteryReader)
        writer = Mock(spec=LogWriter)

        # Initial call: 50% Discharging, Time 1000
        reader.read_all.return_value = (50, "Discharging", 1000)

        monitor = BatteryMonitor(reader, writer)

        # Should write because initial state is None
        self.assertTrue(monitor.process())
        writer.write_line.assert_called_with(50, "Discharging", 1000)

        # Second call: Same values
        writer.write_line.reset_mock()
        self.assertFalse(monitor.process())
        writer.write_line.assert_not_called()

        # Third call: Percentage changed
        reader.read_all.return_value = (49, "Discharging", 1001)
        self.assertTrue(monitor.process())
        writer.write_line.assert_called_with(49, "Discharging", 1001)

        # Fourth call: Status changed
        writer.write_line.reset_mock()
        reader.read_all.return_value = (49, "Charging", 1002)
        self.assertTrue(monitor.process())
        writer.write_line.assert_called_with(49, "Charging", 1002)
