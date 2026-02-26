# Project Conventions

## Structure
- `src/`: Contains all source code.
- `tests/`: Contains all tests.
- `bin/`: Contains executable scripts.

## Naming
- Classes: PascalCase (e.g., `BatteryMonitor`)
- Functions: snake_case (e.g., `report_error`)
- Constants: UPPER_CASE (e.g., `BATTERY_PATH`)
- Files: snake_case (e.g., `battery_monitor.py`)

## Error Handling
- Use `src.batmon.utils.errors.report_error` for all unexpected exceptions.
- Do not use `print` or `stderr` directly for errors.

## Testing
- Use `pytest` for unit testing.
- Mock external dependencies (filesystem, network).
