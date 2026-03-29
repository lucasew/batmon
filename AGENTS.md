# AGENTS.md

This file serves as the source of truth for repository conventions and guidelines for all agents and contributors.

## Project Overview & Operations
- **Task Runner:** `mise` is the primary task runner and tool manager. Use it for all task execution (e.g., `mise run lint`).
- **Python Version:** Pin Python tooling to version `3.12.12`. Use `pylint` for linting, `black` for formatting, and `pytest` for testing. Never use "latest" or "lts".
- **Documentation:** Use standard triple-quote docstrings (`"""..."""`) for Python code. Focus on non-obvious details, control flow, side effects, and system integration points.

## File Locations & Responsibilities
- `batmond` -> Root executable script shim that monitors battery levels.
- `src/batmon/` -> Modularized source code for the batmon application.
- `src/batmon/utils/errors.py` -> Centralized error handling.

## Coding Conventions
- **Error Handling:** All error handling MUST use the centralized reporting function `src.batmon.utils.errors.report_error`. Direct logging via `print` or `stderr` is explicitly forbidden.
- **File I/O:** Always specify `encoding='utf-8'` when opening files in Python to prevent cross-platform reading and writing errors.
- **Execution Shims:** Ensure the shebang (`#! /usr/bin/env python`) is strictly preserved at the very top of executable scripts like `batmond`.
- **Git Hygiene:** Never commit Python bytecode artifacts (`__pycache__/*.pyc`) or tooling/bootstrap scripts like `install-mise.sh`. Stage files explicitly (`git add <path>`); never use `git add -A` or `git add .`.
