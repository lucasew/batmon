"""Module for reading battery status."""
import os
from time import time
from typing import Tuple
from .config import BATTERY_PATH

class BatteryReader:
    """Reads battery information from the system."""

    def __init__(self, battery_path: str = BATTERY_PATH):
        self.battery_path = battery_path

    def _read_file(self, filename: str) -> str:
        """Reads a file from the battery directory."""
        path = os.path.join(self.battery_path, filename)
        with open(path, 'r', encoding='utf-8') as f:
            return f.read().strip()

    def read_percentage(self) -> int:
        """Reads the battery capacity percentage."""
        return int(self._read_file('capacity'))

    def read_status(self) -> str:
        """Reads the battery status (e.g., Charging, Discharging)."""
        return self._read_file('status')

    def read_time(self) -> int:
        """Returns the current timestamp."""
        return int(time())

    def read_all(self) -> Tuple[int, str, int]:
        """Reads all battery metrics."""
        return self.read_percentage(), self.read_status(), self.read_time()
