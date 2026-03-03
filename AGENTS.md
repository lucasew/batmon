# Project Conventions

## Layout

-   **`src/`:** The source code of the project. Group by domain and responsibility.
-   **`tests/`:** Unit and integration tests.
-   **`batmond`:** The entrypoint shim script for the daemon. Modifies `sys.path` and runs the main module.

## Error Handling

-   All error handling must use the centralized reporting function `src.batmon.utils.errors.report_error`.
-   Direct logging via `print` or `sys.stderr` is forbidden in `except` blocks.
-   "Out of scope" is not an excuse to swallow errors. Catch blocks must log using `report_error`.

## Tooling

-   Use `mise` as the task runner and tool manager.
-   Run linting with `mise run lint`.
-   Run tests with `mise run test`.
-   Run all CI checks with `mise run ci`.

## Structure Guidelines

-   Things that change together should live together (colocation).
-   A directory should have a single, clear purpose.
-   Avoid sparse directories (one or two files with no reason to be isolated); merge into their parent.
-   Replace magic numbers and strings with named constants.
