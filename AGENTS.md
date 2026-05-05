# Repository Guidelines

## Project Structure & Module Organization
Core application code lives in `reasoning_agent/`. Key modules include `main.py` for the CLI entry point, `agent.py` for orchestration, `deps.py` and `schemas.py` for shared types, and `forager.py` / `memory.py` for tool integrations. Tests live in `tests/` and mirror module names, for example `tests/test_forager.py`. Utility scripts belong in `scripts/`, with the current database helper at `scripts/migrate_trace_memory.py`. Supporting notes and working docs are under `docs/`, `demos/`, and `proactivity/`.

Keep contributor changes scoped to tracked project files. The repository root also contains many personal or environment-specific directories that are not part of the core agent.

## Build, Test, and Development Commands
- `python -m venv .venv && source .venv/bin/activate`: create and activate a local virtual environment.
- `pip install -r requirements.txt`: install runtime and test dependencies.
- `python -m reasoning_agent "Summarize the repo"`: run the CLI agent against the current working directory.
- `python -m reasoning_agent --resume`: resume the previous interrupted session.
- `pytest`: run the full test suite.
- `pytest tests/test_memory.py -q`: run a focused test file during iteration.

## Coding Style & Naming Conventions
Use Python with 4-space indentation, type hints, and concise module docstrings where behavior is non-obvious. Follow existing naming patterns: `snake_case` for functions and modules, `PascalCase` for dataclasses and schemas, and descriptive test names such as `test_tool_search_handles_tavily_5xx`. Prefer small, single-purpose functions and keep CLI-facing behavior in `reasoning_agent/main.py`.

No formatter or linter config is checked in today, so match the surrounding style and keep imports tidy and grouped consistently.

## Testing Guidelines
Tests use `pytest` with `pytest-asyncio` (`asyncio_mode = auto` in `pytest.ini`). Add or update tests alongside every behavior change, especially around orchestration, schema validation, memory, and external-tool fallbacks. Mock networked integrations such as Tavily instead of making live calls.

## Commit & Pull Request Guidelines
Recent history follows Conventional Commit style, usually `feat(scope): summary` or `feat: summary`. Keep commit subjects imperative and scoped when useful, for example `fix(memory): guard empty recall results`.

Pull requests should include a short description of behavior changes, the test command(s) you ran, and any relevant sample CLI invocation or output. Link related issues when applicable and call out migration or config changes explicitly.
