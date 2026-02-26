"""Module for writing battery logs."""
import sys
from typing import TextIO

class LogWriter:
    """Handles writing logs to file and optionally to stderr."""
    # pylint: disable=too-few-public-methods

    def __init__(self, destination: TextIO, print_to_stderr: bool = False):
        self.destination = destination
        self.print_to_stderr = print_to_stderr

    def write_line(self, percentage: int, status: str, timestamp: int) -> None:
        """Formats and writes a log line."""
        line = f"{percentage},{status},{timestamp}\n"

        self.destination.write(line)
        self.destination.flush()

        if self.print_to_stderr:
            sys.stderr.write(line)
            sys.stderr.flush()
