# Contributing

Thanks for considering a contribution to RepoGuard.

## Before you start

- Search existing issues to avoid duplicate work.
- For a substantial change, open an issue first to discuss the approach.
- Keep changes focused and explain the user problem they solve.

## Development setup

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
python -m pip install -e ".[dev]"
```

## Checks

```bash
pytest
ruff check .
```

Add tests for bug fixes and new behavior. Do not add runtime dependencies without explaining why they are needed.

## Pull requests

Include a clear summary, motivation, testing performed, and any relevant limitations. Be respectful and constructive in review discussions.
