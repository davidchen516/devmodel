# AGENTS.md

Instructions for coding agents working on this repository.

## Project

`devmodel` is a tiny Python statistics library used as a dsh-superagent testbed.
Python 3.10+, standard library only.

## Layout

- `devmodel/` — library code (`stats.py`, `cli.py`, `__main__.py`).
- `tests/` — pytest suite.

## Commands

- Run all tests: `python3 -m pytest` (from the repository root).
- Run the CLI: `python3 -m devmodel --stat mean 1 2 3`.

## Conventions

- Keep changes small and focused on the Issue's acceptance criteria.
- Add or update pytest tests for every behavior change; all tests must pass
  before delivery.
- Standard library only; do not add runtime dependencies.
- Do not change the public API beyond what the Issue requires.
- Never rewrite unrelated code, branches, or other people's uncommitted work.
