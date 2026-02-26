"""Entry point for batmon."""
import sys
import argparse
from time import sleep

from .config import DEFAULT_DELAY, DEFAULT_LOG_FILE
from .reader import BatteryReader
from .writer import LogWriter
from .monitor import BatteryMonitor
from .utils.errors import report_error

def parse_args(args=None):
    """Parses command line arguments."""
    parser = argparse.ArgumentParser(
        prog="batmond",
        description="Monitors battery level and saves for analysis"
    )
    parser.add_argument(
        '-f', '--file',
        dest='destination',
        default=DEFAULT_LOG_FILE,
        help="Where to store the logs"
    )
    parser.add_argument(
        '-t', '--delay',
        dest='delay',
        default=DEFAULT_DELAY,
        type=int,
        help="Read values and write to file every x seconds"
    )
    parser.add_argument(
        '-p', '--print',
        dest='print_output',
        action='store_true',
        help="Print readings to stderr"
    )
    return parser.parse_args(args)

def main():
    """Main execution function."""
    args = parse_args()

    try:
        sys.stderr.write("Initializing...\n")
        sys.stderr.flush()

        with open(args.destination, 'a', encoding='utf-8') as dest_file:
            reader = BatteryReader()
            writer = LogWriter(dest_file, args.print_output)
            monitor = BatteryMonitor(reader, writer)

            while True:
                if not monitor.process():
                    sleep(args.delay)

    except KeyboardInterrupt:
        sys.stderr.write("Stopping...\n")
        sys.exit(0)
    except Exception as e: # pylint: disable=broad-exception-caught
        report_error(e)
        sys.exit(1)

if __name__ == "__main__":
    main()
