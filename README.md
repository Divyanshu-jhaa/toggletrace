# toggletrace

A cli to deterministically identify and configure feature flags in an application.

## Installation

```bash
pip install toggletrace
# or with uv
uv pip install toggletrace
```

## Development

Requires Python >=3.11 and [uv](https://docs.astral.sh/uv/).

```bash
# clone and sync
git clone https://github.com/your-org/toggletrace
cd toggletrace
uv sync              # creates .venv and installs dev deps
uv run toggletrace --help
uv run toggletrace --version

# one-command quality gates
uv run ruff check .
uv run ruff format --check .
uv run mypy src
uv run pytest
```

Pre-commit:

```bash
uv run pre-commit install
pre-commit run --all-files
```

## CLI

```bash
toggletrace --help
toggletrace --version
python -m toggletrace --help
```

## License

MIT
