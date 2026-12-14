# Reproducibility

## Verify the software checkout

Record the Git commit and follow the [installation guide](docs/development/installation.md). Use the pinned Python version and the dependency lock for this checkout. Run these checks from the repository root:

```text
uv sync --frozen
uv run ruff check src tests --no-cache
uv run pytest -q -p no:cacheprovider tests/unit/test_repo_guard.py tests/unit/test_config_and_paths.py tests/unit/test_doctor_cli.py
```

These checks exercise repository hygiene, configuration paths and the CLI doctor. They do not use research datasets or validate experimental results.

## Read the research evidence

Use the [dataset provenance record](docs/datasets/dataset_provenance.md), [results overview](docs/results/results_overview.md) and [documented limitations](docs/results/limitations.md) when interpreting a public research record. For an authorized reproduction, identify the exact protocol revision, code commit, inputs and evaluation scope. Confirm access and applicable terms before obtaining or sharing data. Keep machine-local configuration and research artifacts outside Git. [Data governance](docs/datasets/data_governance.md)
