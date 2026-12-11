# SPDX-License-Identifier: Apache-2.0 OR MIT
# Developer targets; CI runs the same ones. DEVELOPMENT.md maps each to
# its workflow job.
# Source-only scaffold (no CLI binary): manpage and shell completions do not apply.
.PHONY: check lint complexity test sec docs docs-site linkcheck docs-lint versions api-check deps sbom reproducible demo clean

check: lint complexity test docs docs-site linkcheck versions api-check deps

lint:
	poetry run ruff check tests scripts fuzz
	poetry run ruff format --check tests scripts fuzz

complexity:
	poetry run python scripts/check_complexity.py
	poetry run complexipy scripts tests '{{cookiecutter.project_name}}/{{cookiecutter.module_name}}' --max-complexity-allowed 15 --quiet

test:
	poetry run pytest

sec:
	poetry run pip-audit --progress-spinner off

docs:
	poetry run python scripts/render_readme.py --check

docs-site:
	python3 scripts/build_docs.py --strict

linkcheck:
	python3 scripts/check_links.py

docs-lint:
	poetry run codespell
	npx --yes markdownlint-cli2@0.23.3 "**/*.md"

demo:
	poetry run vhs .github/demo.tape

versions:
	python3 scripts/check_release.py
	python3 scripts/release_notes.py check

api-check:
	python3 scripts/check_api.py

deps:
	python3 scripts/check_dependencies.py

sbom:
	python3 scripts/generate_sbom.py

reproducible:
	python3 scripts/check_reproducible.py

clean:
	rm -rf build/ dist/ site/ htmlcov/
