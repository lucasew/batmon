# AGENTS.md

## Project Philosophy
- **Essentialism:** Only write necessary comments and code.
- **Value-Driven:** Focus on non-obvious details and the *why* rather than the *what*.
- **Onboarding-Friendly:** Teach the reader. Explain side effects, edge cases, permission requirements, and performance implications.
- **Source of Truth:** Ensure docs match current code.

## Documentation Standards
- Detect and fix drift before adding new docs.
- Use the standard docstring format for Python (`""" """`).
- Avoid line comments (`#`) unless inside function bodies for specific instructions.
- NO OBVIOUS COMMENTS. Don't state the obvious; explain the non-obvious nuances, flow, and integration points.
- Never change anything that would be run (code, dependencies) while doing doc PRs.
- Avoid redundant typing info, "To Do" comments, ghost comments, and verbose getters/setters descriptions.

## Error Handling
- Never ignore errors or leave empty `except` blocks.
- Use centralized error reporting if available. If not, log errors with adequate context (message, stack, metadata) before exiting or continuing. No silent failures.

## Testing and Verification
- Pass `mise run lint`.
- Do not just rely on automated tests; perform manual sanity checks by tracing the modified code paths.
- Tests must catch real bugs and cover edge cases introduced by new logic. Avoid testing external library internals.

## Tools
- `mise` is the primary task runner and tool manager. Use it for execution (`mise run lint`, etc.). Always pin tools.
- Never commit tooling artifacts, downloaded binaries, temporary installers, or generated executables.

## Operational Memory
- `batmond` -> Main executable script for battery monitoring. Reads battery status, capacity, and current time, then logs these parameters at regular intervals or when state changes.
- `/sys/class/power_supply/BAT1/` -> Standard linux sysfs path used by `batmond` to read hardware battery stats (capacity, status).
