<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

<p align="center">
  <img src="https://cloudcdn.pro/pain001-plugin-template/v1/logos/pain001-plugin-template.svg" alt="pain001-plugin-template logo" width="128" />
</p>

<h1 align="center">pain001-plugin-template</h1>

<p align="center">
  Generate an installable pain001 loader plugin with Cookiecutter and executable contract tests.
</p>

<p align="center">
  <a href="https://github.com/sebastienrousseau/pain001-plugin-template/actions"><img src="https://img.shields.io/github/actions/workflow/status/sebastienrousseau/pain001-plugin-template/ci.yml?style=for-the-badge&logo=github" alt="Build" height="28" /></a>
  <a href="https://github.com/sebastienrousseau/pain001-plugin-template"><img src="https://img.shields.io/badge/distribution-source%20only-fc8d62?style=for-the-badge&color=fc8d62&logo=python" alt="Registry" height="28" /></a>
  <a href="https://sebastienrousseau.com/pain001-plugin-template/"><img src="https://img.shields.io/badge/docs-manual-blue?style=for-the-badge&labelColor=555555&logo=readthedocs" alt="Docs" height="28" /></a>
  <a href="https://scorecard.dev/viewer/?uri=github.com/sebastienrousseau/pain001-plugin-template"><img src="https://img.shields.io/ossf-scorecard/github.com/sebastienrousseau/pain001-plugin-template?style=for-the-badge&label=OpenSSF%20Scorecard&logo=openssf" alt="OpenSSF Scorecard" height="28" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-Apache--2.0%20OR%20MIT-blue.svg?style=for-the-badge" alt="License: Apache-2.0 OR MIT" height="28" /></a>
  <a href="https://github.com/sebastienrousseau/pain001-plugin-template/blob/main/docs/POLICIES.md"><img src="https://img.shields.io/badge/Python-3.11%2B-93450a.svg?style=for-the-badge&logo=python" alt="Python 3.11 or newer" height="28" /></a>
</p>

<p align="center">
  <img src="https://cloudcdn.pro/pain001-plugin-template/v1/images/demo-0.0.98.gif" alt="Rendering the template, running the generated plugin's tests at 100% coverage, and pain001 discovering the installed loader" width="100%" />
</p>

---

## Contents

**Getting started**

- [Install](#install): source checkout and locked dependencies
- [Requirements](#requirements): toolchain floor, platforms
- [Quick Start](#quick-start): render a loader package

**The pain001-plugin-template ecosystem**

- [The pain001-plugin-template ecosystem](#the-pain001-plugin-template-ecosystem): the fourteen pain001 suite repositories and what each is for

**Library reference**

- [Capabilities at a glance](#capabilities-at-a-glance): the current surface by theme
- [Ecosystem comparison](#ecosystem-comparison): short matrix; full table at [`docs/COMPARISON.md`](docs/COMPARISON.md)
- [Benchmarks](#benchmarks): headline numbers; full table at [`docs/BENCHMARKS.md`](docs/BENCHMARKS.md)
- [Features](#features): module-level capability list
- [Configuration](#configuration): core options
- [Examples](#examples): runnable example index

**Operational**

- [When not to use pain001-plugin-template](#when-not-to-use-pain001-plugin-template): limitations
- [Development](#development): make targets, fuzzing, CI
- [Security](#security): guarantees and compliance
- [Documentation](#documentation): all reference docs
- [Stability guarantees](#stability-guarantees): SemVer axis, output stability, minimum toolchain discipline
- [License](#license)

---

## Install

### As a Python library

```sh
git clone https://github.com/sebastienrousseau/pain001-plugin-template.git
cd pain001-plugin-template
poetry install --all-extras
```

Download the versioned source archive from [GitHub Releases](https://github.com/sebastienrousseau/pain001-plugin-template/releases/tag/v0.0.98). This scaffold is distributed as source, not as a PyPI package. Because it ships Cookiecutter template text rather than compiled native binaries, `musl` static binaries do not apply; distro recipes (`pkg/`) and Repology tracking status (not yet tracked in two or more distributions) are documented in [`docs/packaging.md`](docs/packaging.md).

---

## Requirements

Python 3.11 or newer and Poetry. CI checks Python 3.11 and 3.14 on Linux and 3.12 on macOS. See [toolchain policy](docs/POLICIES.md).

| Axis | Minimum toolchain | CI coverage | Policy |
| :--- | :--- | :--- | :--- |
| Python | 3.11 | Python 3.11 and 3.14 on Linux and 3.12 on macOS | Raised only by documented maintainer decision |
| Poetry | 2.0 | 2.5.2 | Locked in `poetry.lock` |

---

## Quick Start

```sh
poetry run cookiecutter . --no-input --output-dir /tmp/pain001-plugins
cd /tmp/pain001-plugins/pain001-loader-example
python -m pip install -e '.[dev]'
python -m pytest -q
python -m pain001 plugins show example
```

The generated parser reads tab-separated text with a header. Replace that parser for your own format while retaining the loader protocol and tests.

---

## The pain001-plugin-template ecosystem

Every repository in the pain001 family shares one lockstep suite version. This scaffold generates third-party loader plugins that integrate with the core library through entry points.

| Component | Purpose | Use case |
| :--- | :--- | :--- |
| [pain001](https://github.com/sebastienrousseau/pain001) | Generation, validation, CLI and REST | Payment-file pipelines |
| [pain001-mcp](https://github.com/sebastienrousseau/pain001-mcp) | Model Context Protocol server | Agent tools for payment data |
| [pain001-lsp](https://github.com/sebastienrousseau/pain001-lsp) | Language Server Protocol server | Editor diagnostics for payment data |
| [pain001-loader-mt101](https://github.com/sebastienrousseau/pain001-loader-mt101) | SWIFT MT101 loader plugin | Convert supported MT101 inputs |
| [pain001-loader-xlsx](https://github.com/sebastienrousseau/pain001-loader-xlsx) | Excel loader plugin | Read .xlsx and .xlsm payment inputs |
| [pain001-mockbank](https://github.com/sebastienrousseau/pain001-mockbank) | Synthetic SFTP bank-response test service | Generate pain.002 replies in integration tests |
| **[pain001-plugin-template](https://github.com/sebastienrousseau/pain001-plugin-template)** | **Cookiecutter plugin scaffold** | **Develop an external loader or validator** |
| [pain001-fast](https://github.com/sebastienrousseau/pain001-fast) | Experimental native validation extension | Optional IBAN, BIC and character-set helpers |
| [pain001.com](https://github.com/sebastienrousseau/pain001.github.io) | Website and browser demo | Browse documentation and try the library |
| [pain001-sdk-go](https://github.com/sebastienrousseau/pain001-sdk-go) | Go client for the REST API, tested with the conformance kit | Call the REST API from Go services |
| [pain001-sdk-java](https://github.com/sebastienrousseau/pain001-sdk-java) | Java client for the REST API, tested with the conformance kit | Call the REST API from JVM applications |
| [pain001-sdk-rust](https://github.com/sebastienrousseau/pain001-sdk-rust) | Rust client for the REST API, tested with the conformance kit | Call the REST API from Rust programs |
| [pain001-sdk-dotnet](https://github.com/sebastienrousseau/pain001-sdk-dotnet) | .NET client for the REST API, tested with the conformance kit | Call the REST API from .NET applications |
| [pain001-sdk-cpp](https://github.com/sebastienrousseau/pain001-sdk-cpp) | C++ client for the REST API, tested with the conformance kit | Call the REST API from C++ programs |

---

## Capabilities at a glance

| Area | Capability | Status |
| :--- | :--- | :--- |
| Cookiecutter scaffold | Parameterized `project_name`, `module_name`, `plugin_name` and `file_extension` template rendering | Implemented; test-gated |
| Entry-point discovery | PEP 621 `hatchling` packaging registered under `[project.entry-points."pain001.loaders"]` | Implemented; test-gated |
| Loader contract | Implements `meta`, `extensions`, `load(path)` and `load_streaming(path, chunk_size)` for `pain001.plugins` | Implemented; test-gated |
| String-preserving parser | Reference TSV parser keeping leading zeroes and decimal scale intact while rejecting ragged row widths | Implemented; test-gated |
| Generated test suite | Preconfigured `pytest` suite with 100% line and branch coverage floor and `ruff` lint and format gates | Implemented; test-gated |
| Generated CI and governance | SHA-pinned GitHub Actions workflow, Dependabot config, dual-licence files, DCO and security templates | Implemented; test-gated |

---

## Ecosystem comparison

This is a scaffold that generates loader plugins for the core, not an alternative payment engine.

| Project | Payment engine | Generated package | Generated tests |
| :--- | :---: | :---: | :---: |
| **pain001-plugin-template** | Delegates to core | Loader on the `pain001.loaders` entry point | pytest, 100% line and branch coverage |

See [`docs/COMPARISON.md`](docs/COMPARISON.md) for the evidence and complete matrix.

---

## Benchmarks

No throughput benchmark is claimed for this initial iteration.

| Scenario | Result | Environment |
| :--- | ---: | :--- |
| Throughput | Not measured | Not applicable |

See [`docs/BENCHMARKS.md`](docs/BENCHMARKS.md) for methodology and full results.

---

## Features

- **Ready-to-install loader package**: Generates a PEP 621 Python distribution built with `hatchling` and discovered automatically by `pain001` via the `pain001.loaders` entry point.
- **Full `AbstractLoader` implementation**: Supplies `PluginMeta`, `PAIN001_API_VERSION`, `extensions`, eager `load(path)` and chunked `load_streaming(path, chunk_size)` returning `LoaderResult` rows.
- **Exact text preservation**: Keeps every parsed field as a string so account identifiers retain leading zeroes and payment amounts keep their exact decimal scale without floating-point coercion.
- **Strict structural checks**: Rejects empty files, duplicate or blank header columns and rows whose column count does not match the header row.
- **100% coverage and linting out of the box**: Ships a runnable `pytest` suite (`fail_under = 100` line and branch) and `ruff` configuration verified in the scaffold's own CI across multiple rendered package names.
- **Synchronized CI and community files**: Emits SHA-pinned GitHub Actions workflows matching the scaffold's action pins alongside `SECURITY.md`, `CONTRIBUTING.md`, `CHANGELOG.md` and dual `Apache-2.0 OR MIT` licences.

---

## Configuration

Cookiecutter prompts for `project_name`, `module_name`, `plugin_name` and `file_extension`. Use Python identifiers for `module_name` and a lowercase dotted suffix for `file_extension`. The generated package starts at 0.0.1.

---

## Examples

The generated `ExampleLoader` and tests form the worked example. See [authoring guide](docs/usage.md) for all four core extension contracts.

---

## When not to use pain001-plugin-template

- Do not use this scaffold when `pain001`'s built-in CSV, SQLite, JSON, JSONL or Parquet loaders, or the companion `pain001-loader-mt101` and `pain001-loader-xlsx` packages, already read your input format.
- Do not treat the bundled tab-separated parser as a production bank-format specification; replace the example parsing logic with your format's real grammar and validation rules.
- Do not assume entry-point plugins run inside a security sandbox; `pain001` imports discovered plugins in process with full host Python privileges.
- Do not use this loader-only template directly for `pain001.validators`, `pain001.schemes` or `pain001.writers` extensions without adapting the protocol to the [core plugin contract](https://github.com/sebastienrousseau/pain001/blob/main/docs/plugins.md).

---

## Development

```bash
poetry install --all-extras
make check      # lint, complexity, tests at 100% coverage, README, versions
make sec        # pip-audit
make docs-lint  # codespell and markdownlint
```

Tests render the template, install the plugin into an isolated directory, run its own tests and lint, and check that pain001 discovers it. README changes come from docs/readme-values.json and scripts/render_readme.py; CI rejects drift. [DEVELOPMENT.md](DEVELOPMENT.md) maps every CI gate to its local command.

---

## Security

Review templates and plugin code before execution. Use synthetic fixtures only. The example preserves strings; it does not infer missing identifiers or monetary data. No signing or sandbox boundary is claimed. The project holds the [OpenSSF Best Practices passing badge](https://www.bestpractices.dev/projects/16560).

Report vulnerabilities according to [`SECURITY.md`](SECURITY.md).

---

## Documentation

| Document | Scope |
| :--- | :--- |
| [Live manual](https://sebastienrousseau.com/pain001-plugin-template/) | Rendered HTML manual and generated-loader API reference |
| [Authoring guide](docs/usage.md) | Cookiecutter prompts, loader protocol and plugin discovery |
| [Plugin contract (core)](https://github.com/sebastienrousseau/pain001/blob/main/docs/plugins.md) | Core `AbstractLoader`, `AbstractValidator`, `AbstractScheme` and `AbstractWriter` contracts |
| [Architecture](docs/ARCHITECTURE.md) | Scaffold vs generated-plugin layers and entry-point flow |
| [Migration guide](docs/MIGRATION.md) | Moving custom input parsers onto the entry-point scaffold |
| [Packaging guide](docs/packaging.md) | Source archive distribution, staged installs and distro recipes |
| [ADR-0001](docs/adr/0001-entry-point-plugin-scaffold.md) | Entry-point plugin scaffold decision record |
| [Developer guide](DEVELOPMENT.md) | Toolchain setup and local reproduction of every CI gate |
| [Implementation plan](https://github.com/sebastienrousseau/pain001/blob/main/docs/IMPLEMENTATION-PLAN.md) | Family-wide roadmap and scorecards |

---

## Stability guarantees

Version 0.0.98, in lockstep with the pain001 suite. The scaffold's first tagged release was 0.0.82; each release advances with the suite by one 0.0.1 step. Generated third-party plugins retain their own initial 0.0.1 version. The core plugin contract remains pre-1.0.

---

## License

Dual-licensed under [Apache-2.0](LICENSE-APACHE) OR [MIT](LICENSE-MIT), at your option. See [LICENSE](LICENSE). Dependencies retain their own licences.

Copyright &copy; 2026 <a href="https://sebastienrousseau.com/" rel="author">Sebastien Rousseau</a>.
