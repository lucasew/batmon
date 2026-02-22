# Project Conventions

## Tooling

This project uses `mise` for task management and tooling.
- **Lint:** `mise run lint`
- **Format:** `mise run fmt`
- **Test:** `mise run test`
- **Install:** `mise run install`
- **CI:** `mise run ci`

## Error Handling

- **Centralized Error Reporting:** All errors must be reported via a centralized function. In this project, use `batmond.report_error(e)` (or similar).
  - Do not use `print` or `stderr.write` for errors directly.
