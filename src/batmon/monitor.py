"""Core monitoring logic."""
from typing import Optional, Tuple
from .reader import BatteryReader
from .writer import LogWriter

class BatteryMonitor:
    """Orchestrates reading battery status and writing logs."""
    # pylint: disable=too-few-public-methods

    def __init__(self, reader: BatteryReader, writer: LogWriter):
        self.reader = reader
        self.writer = writer
        self.last_percentage: Optional[int] = None
        self.last_status: Optional[str] = None

    def _update_state(self) -> Tuple[int, str, int]:
        """Reads current state."""
        return self.reader.read_all()

    def process(self) -> bool:
        """
        Reads current state, checks for changes, and writes log if changed.
        Returns True if a log was written, False otherwise.
        """
        percentage, status, timestamp = self._update_state()

        if percentage != self.last_percentage or status != self.last_status:
            self.last_percentage = percentage
            self.last_status = status
            self.writer.write_line(percentage, status, timestamp)
            return True

        return False
