import sys

class BatteryLogger:
    """
    Handles formatting and outputting battery readings.
    """
    def __init__(self, destinationfd, is_print):
        self.destination = destinationfd
        self.is_print = is_print

    def _make_line(self, percentage: int, status: str, time_val: int) -> str:
        return ",".join(map(str, [percentage, status, time_val])) + "\n"

    def handle_line(self, percentage: int, status: str, time_val: int):
        line = self._make_line(percentage, status, time_val)
        if self.is_print:
            sys.stderr.write(line)
            sys.stderr.flush()
        self.destination.write(line)
        self.destination.flush()
