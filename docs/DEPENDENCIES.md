<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# Dependency Inventory

Direct dependencies declared in [`pyproject.toml`](../pyproject.toml) and held
to [`dependency-baseline.json`](../dependency-baseline.json) (`AGENTS.md`
section 11).

## Scaffold verification dependencies

| Package | Scope | Rationale |
| :--- | :--- | :--- |
| `cookiecutter` | Main | Renders `{{cookiecutter.project_name}}/` into a standalone plugin package |
| `pain001` | Main | Core plugin protocol and entry-point discovery verification |
| `hatchling` | Main | Offline build backend for installing rendered plugins in tests |
| `certifi` | Main | Explicit floor pinning transitive `requests` CA bundle past PYSEC-2026-4320 |
| `pytest` | Dev | Test runner for scaffold and rendered plugin verification |
| `pytest-cov` | Dev | 100% line and branch coverage gate |
| `ruff` | Dev | Linter, formatter, McCabe complexity and docstring gate |
| `pip-audit` | Dev | Python advisory audit gate |
| `filelock` | Dev | Explicit floor pinning transitive `cachecontrol` dependency past advisories |
| `msgpack` | Dev | Explicit floor pinning transitive `cachecontrol` dependency past CVE-2026-114613 |
| `editables` | Dev | Offline editable installation (`pip install -e`) in `tests/test_readme.py` |
| `radon` | Dev | Cyclomatic and Halstead complexity checks |
| `complexipy` | Dev | Cognitive complexity checks |
| `codespell` | Docs-lint | Spelling check across template and documentation sources |
