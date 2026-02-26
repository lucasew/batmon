"""Centralized error reporting."""
import sys

def report_error(exception: Exception) -> None:
    """
    Reports an error to the centralized monitoring system.
    For now, it writes to stderr, but this can be extended to Sentry/etc.
    """
    # In a real app, this would send to Sentry
    sys.stderr.write(f"ERROR: {str(exception)}\n")
    sys.stderr.flush()
