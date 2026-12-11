<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# Migrating Custom Input Scripts to pain001-plugin-template

This guide shows how to migrate standalone CSV/TSV pre-conversion scripts or
forked `pain001` loaders into an installable `pain001.loaders` plugin package.

## From standalone pre-processing scripts

| Concern | Ad-hoc CSV converter script | Generated `pain001` loader plugin |
| :--- | :--- | :--- |
| Discovery | Intermediate temporary CSV file on disk | Direct `pain001` CLI and Python API discovery via `pain001.loaders` |
| Memory profile | Often loads entire dataset in memory | Bounded `load_streaming(path, chunk_size)` chunks |
| Numeric fidelity | Risk of float coercion or stripped zeroes | Strings preserved end to end |
| Verification | Manual spot checks | Generated `pytest` suite gated at 100% line and branch coverage |

## Migration steps

1. Render a fresh package from this scaffold:
   `poetry run cookiecutter . --output-dir /tmp/plugins`.
2. Move your format parser into `<module_name>/__init__.py` inside
   `load_streaming`, yielding `LoaderResult(rows=..., source_hint=path)` in
   bounded chunks of `chunk_size`.
3. Keep all parsed amounts, dates, IBANs and identifiers as `str` values rather
   than converting them to `float` or `int`.
4. Replace the sample TSV fixtures in `tests/test_loader.py` with synthetic
   records for your format (never real account numbers or personal data) and
   run `pytest` and `ruff check .`.
