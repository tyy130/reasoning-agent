# reasoning-agent

Clean extracted repository for the Python reasoning agent project.

Included in this repo:
- `reasoning_agent/` core application package
- `tests/` pytest suite
- `scripts/migrate_trace_memory.py` database helper
- `requirements.txt` runtime and test dependencies
- `pytest.ini` pytest configuration
- `AGENTS.md` contributor guidance

Intentionally excluded from this extracted repo:
- unrelated home-directory docs
- machine-level utility scripts
- unrelated demos and experiments
- other top-level projects from `/home/tyler`

Quick start:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest
```
