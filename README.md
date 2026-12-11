<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->
<!--
README template. Global rules: see ~/Code/AGENTS.md and ~/Code/REPO-STANDARD.md.
Releases adhere strictly to https://github.com/sebastienrousseau/passmcp/releases/tag/v0.0.5
Every image (logo, demo) uses an absolute https URL so it renders on PyPI,
crates.io, npm and other registries, which do not resolve relative paths.
-->

<p align="center">
  <img src="https://cloudcdn.pro/pain001/v1/logos/pain001.svg" alt="pain001-plugin-template logo" width="128" />
</p>

<h1 align="center">pain001-plugin-template</h1>

<p align="center">
  Generate an installable pain001 loader plugin with Cookiecutter and executable contract tests.
</p>

<p align="center">
  <a href="https://github.com/sebastienrousseau/pain001-plugin-template/actions"><img src="https://img.shields.io/github/actions/workflow/status/sebastienrousseau/pain001-plugin-template/ci.yml?style=for-the-badge&logo=github" alt="Build" height="28" /></a>
  <a href="https://github.com/sebastienrousseau/pain001-plugin-template"><img src="https://img.shields.io/badge/distribution-source%20only-fc8d62?style=for-the-badge&color=fc8d62&logo=python" alt="Registry" height="28" /></a>
  <a href="docs/usage.md"><img src="https://img.shields.io/badge/docs-source-blue.svg?style=for-the-badge&labelColor=555555&logo=readthedocs" alt="Docs" height="28" /></a>
  <a href="https://scorecard.dev/viewer/?uri=github.com/sebastienrousseau/pain001-plugin-template"><img src="https://img.shields.io/ossf-scorecard/github.com/sebastienrousseau/pain001-plugin-template?style=for-the-badge&label=OpenSSF%20Scorecard&logo=openssf" alt="OpenSSF Scorecard" height="28" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-Apache--2.0%20OR%20MIT-blue.svg?style=for-the-badge" alt="License: Apache-2.0 OR MIT" height="28" /></a>
  <a href="https://github.com/sebastienrousseau/pain001-plugin-template/blob/main/docs/POLICIES.md"><img src="https://img.shields.io/badge/Python-3.11%2B-93450a.svg?style=for-the-badge&logo=python" alt="Python 3.11 or newer" height="28" /></a>
</p>

<p align="center">
  <img src="https://cloudcdn.pro/pain001-plugin-template/v1/images/demo-0.0.97.gif" alt="Rendering the template, running the generated plugin's tests at 100% coverage, and pain001 discovering the installed loader" width="100%" />
</p>

---

## Contents

**Getting started**

- [Install](#install): source checkout and locked dependencies
- [Requirements](#requirements): toolchain floor, platforms
- [Quick Start](#quick-start): render a loader package

**The pain001-plugin-template ecosystem**

- [The pain001-plugin-template ecosystem](#the-pain001-plugin-template-ecosystem): core library and this companion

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

Download the versioned source archive from [GitHub Releases](https://github.com/sebastienrousseau/pain001-plugin-template/releases/tag/v0.0.97). This scaffold is distributed as source, not as a PyPI package. Because it ships Cookiecutter template text rather than compiled native binaries, `musl` static binaries do not apply; distro recipes (`pkg/`) and Repology tracking status (not yet tracked in two or more distributions) are documented in [`docs/packaging.md`](docs/packaging.md).

---

## Requirements

Python 3.11 or newer and Poetry. CI checks the floor and current Python on Linux and macOS. See [toolchain policy](docs/POLICIES.md).

| Axis | Minimum toolchain | CI coverage | Policy |
| :--- | :--- | :--- | :--- |
| Python | 3.11 | 3.11 to 3.14 (Linux, macOS) | Raised only by documented maintainer decision |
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

This companion builds on the core pain001 library without bundling a second payment engine.

| Component | Purpose | Use case |
| :--- | :--- | :--- |
| [pain001](https://github.com/sebastienrousseau/pain001) | ISO 20022 generation and validation | Supply payment contracts and XML serialization |

---

## Capabilities at a glance

| Area | Capability | Status |
| :--- | :--- | :--- |
| Plugin authoring | Entry-point packaging, streaming loader scaffold and generated tests | Implemented; test-gated |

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

Preserves leading zeroes and decimal scale, rejects malformed row widths, supports bounded streaming chunks and exposes package metadata through pain001 discovery.

---

## Configuration

Cookiecutter prompts for project_name, module_name, plugin_name and file_extension. Use Python identifiers for module_name and a lowercase dotted suffix for file_extension. The package starts at 0.0.1.

---

## Examples

The generated ExampleLoader and tests form the worked example. See [authoring guide](docs/usage.md) for all four core extension contracts.

---

## When not to use pain001-plugin-template

Do not use the demonstration parser as a bank-format specification or assume plugins are sandboxed. Plugins run with the host Python process's permissions.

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

[Authoring guide](docs/usage.md) · [Plugin contract (core)](https://github.com/sebastienrousseau/pain001/blob/main/docs/plugins.md) · [Migration guide](docs/MIGRATION.md) · [Packaging guide](docs/packaging.md) · [ADRs](docs/adr/0001-entry-point-plugin-scaffold.md) · [Developer guide](DEVELOPMENT.md) · [Architecture](docs/ARCHITECTURE.md) · [Implementation plan](https://github.com/sebastienrousseau/pain001/blob/main/docs/IMPLEMENTATION-PLAN.md) · [Family map](https://github.com/sebastienrousseau/pain001#the-pain001-ecosystem)

---

## Stability guarantees

Version 0.0.97, in lockstep with the pain001 suite. The scaffold's first tagged release was 0.0.82; each release advances with the suite by one 0.0.1 step. Generated third-party plugins retain their own initial 0.0.1 version. The core plugin contract remains pre-1.0.

---

## License

Dual-licensed under [Apache-2.0](LICENSE-APACHE) OR [MIT](LICENSE-MIT), at your option. Dependencies retain their own licences.
