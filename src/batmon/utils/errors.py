import sys

def report_error(e):
    """
    Centralized error reporting function.
    """
    sys.stderr.write(str(e) + "\n")
    sys.exit(1)
