# Contributing

Thanks for taking the time to improve this project.

## Local Setup

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
```

Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"
```

## Quality Checks

Run these before opening a pull request:

```bash
python -m ruff check .
python -m unittest discover -v
python -m compileall network_scanner tests
```

## Development Notes

- Keep scanning behavior permission-friendly and defensive.
- Prefer small, focused modules over large scripts.
- Add tests for parser behavior, scanner behavior, and CLI regressions.
- Do not introduce platform-specific behavior unless Windows and Linux compatibility are preserved.
