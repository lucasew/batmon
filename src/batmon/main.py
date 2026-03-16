from argparse import ArgumentParser
from sys import argv, stderr
from time import sleep

from src.batmon.logger import BatteryLogger
from src.batmon.monitor import BatteryMonitor
from src.batmon.utils.errors import report_error

def main():
    parser = ArgumentParser(prog="batmond", description="Monitores battery level and saves somewhere for analysis")
    parser.add_argument('-f', dest='destination', default="batmon.log", help="Where to store the logs")
    parser.add_argument('-t', dest='delay',       default=5, type=int, help="Read values and write to file every x seconds")
    parser.add_argument('-p', dest='print',       action='store_true',  help="Print readings")
    args = parser.parse_args(args=argv[1:])
    try:
        stderr.write("Initializing...\n")
        stderr.flush()

        logger = BatteryLogger(open(args.destination, 'a'), args.print)
        app = BatteryMonitor(logger)

        while(1):
            if not app.next():
                sleep(args.delay)
    except Exception as e:
        report_error(e)

if __name__ == "__main__":
    main()
