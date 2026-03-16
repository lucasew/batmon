from src.batmon.reader import BatteryReader
from src.batmon.logger import BatteryLogger

class BatteryMonitor:
    """
    Tracks battery state and delegates output to BatteryLogger.
    """
    def __init__(self, logger: BatteryLogger):
        self.logger = logger
        self.percentage = BatteryReader.read_percentage()
        self.status = BatteryReader.read_status()
        self.time = BatteryReader.read_time()
        self.logger.handle_line(self.percentage, self.status, self.time)

    def _read_all(self):
        return BatteryReader.read_percentage(), BatteryReader.read_status(), BatteryReader.read_time()

    def _update_states(self) -> bool:
        v = self._read_all()
        if v[:-1] != (self.percentage, self.status):
            self.percentage, self.status, self.time = v
            return True
        return False

    def next(self):
        """
        Reads states, if states changed log it and return the states.
        Otherwise return None.
        """
        if self._update_states():
            self.logger.handle_line(self.percentage, self.status, self.time)
            return self.percentage, self.status, self.time
        return None
