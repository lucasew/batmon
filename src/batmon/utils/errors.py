import sys
import traceback

def report_error(e: Exception, context: str = None):
    """Centralized error reporting."""
    if context:
        sys.stderr.write(f"Context: {context}\n")
    traceback.print_exc(file=sys.stderr)
