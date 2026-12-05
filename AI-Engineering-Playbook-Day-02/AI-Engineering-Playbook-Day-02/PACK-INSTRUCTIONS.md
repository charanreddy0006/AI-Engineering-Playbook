# Day 2 — Python for AI Engineering

Requires Python 3.11+.

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
python -m pip install -e ".[dev]"
pytest
ruff check .
mypy src
```

Extract into the root of your existing repository and merge folders. This pack deliberately
does not include a root README.md, preserving the README you already created.

Suggested commit:
`feat(python): add advanced Python engineering foundations and labs`
