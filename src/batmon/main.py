"""Entry point for batmon."""
import sys
from time import time, sleep
from argparse import ArgumentParser

from .utils.errors import report_error

BATTERY_PATH = '/sys/class/power_supply/BAT1/%s'

class Batmon:
    """Class to monitor and log battery state."""
    def __init__(self, log_file, is_print):
        self.log_file = log_file
        self.is_print = is_print
        self.percentage = Batmon.read_percentage()
        self.status = Batmon.read_status()
        self.time = Batmon.read_time()
        self._handle_line()

    def _read_all(self):
        return Batmon.read_percentage(), Batmon.read_status(), Batmon.read_time()

    def _update_states(self) -> bool:
        v = self._read_all()
        if v[:-1] != (self.percentage, self.status):
            self.percentage, self.status, self.time = v
            return True
        return False

    def _make_line(self) -> str:
        return ",".join(map(str, [self.percentage, self.status, self.time])) + "\n"

    def _handle_line(self):
        line = self._make_line()
        if self.is_print:
            sys.stderr.write(line)
            sys.stderr.flush()
        self.log_file.write(line)
        self.log_file.flush()

    def next(self) -> bool:
        """Reads current state, writes if changed. Returns new states if changed."""
        if self._update_states():
            self._handle_line()
            return self.percentage, self.status, self.time
        return None

    @staticmethod
    def _get_power_supply_parameter(what: str):
        with open(BATTERY_PATH % what, encoding="utf-8") as f:
            return f.read().strip()

    @staticmethod
    def read_percentage() -> int:
        """Reads current battery capacity percentage."""
        return int(Batmon._get_power_supply_parameter('capacity'))

    @staticmethod
    def read_status() -> str:
        """Reads current battery charging status."""
        return Batmon._get_power_supply_parameter('status')

    @staticmethod
    def read_time() -> int:
        """Reads current system time."""
        return int(time())

def main():
    """Main program entrypoint."""
    parser = ArgumentParser(
        prog="batmond",
        description="Monitors battery level and saves somewhere for analysis"
    )
    parser.add_argument(
        '-f', dest='destination', default="batmon.log", help="Where to store the logs"
    )
    parser.add_argument(
        '-t', dest='delay', default=5, type=int,
        help="Read values and write to file every x seconds"
    )
    parser.add_argument(
        '-p', dest='print', action='store_true', help="Print readings"
    )
    args = parser.parse_args()

    try:
        sys.stderr.write("Initializing...\n")
        sys.stderr.flush()
        with open(args.destination, 'a', encoding="utf-8") as f:
            app = Batmon(f, args.print)
            while True:
                if not app.next():
                    sleep(args.delay)
    except KeyboardInterrupt:
        sys.exit(0)
    except Exception as e:  # pylint: disable=broad-exception-caught
        report_error(e)
        sys.exit(1)

if __name__=="__main__":
    main()
