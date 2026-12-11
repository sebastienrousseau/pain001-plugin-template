<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# ADR 0001: Structural PEP 544 Entry-Point Loader Scaffold

* **Status**: Accepted
* **Date**: 2026-12-11
* **Deciders**: Sebastien Rousseau

## Context

Downstream teams extending `pain001` with proprietary or legacy payment file
formats (fixed-width ERP dumps, bank-specific flat files, treasury exports)
need a repeatable way to package, test and register a third-party loader
without patching `pain001` core or inheriting fragile base classes.

## Decision

1. **Entry-point discovery (`pain001.loaders`)**: Generated plugins declare a
   standard Python entry point in `pyproject.toml` under
   `[project.entry-points."pain001.loaders"]` and expose `PluginMeta` with
   `PAIN001_API_VERSION`.
2. **Structural protocol conformance**: `ExampleLoader` implements `load` and
   `load_streaming` without subclassing a concrete core loader, decoupling
   third-party packages from internal `pain001` class hierarchies.
3. **String-preserving tabular reference parser**: The generated demonstration
   loader reads UTF-8 tab-separated text while keeping all cell values as raw
   strings so leading zeroes, IBAN formatting and exact decimal scale survive
   untouched until core schema validation.
4. **Independent plugin versioning**: The scaffold itself tracks the `pain001`
   suite version in lockstep (from `0.0.82` onward), while every freshly
   rendered third-party plugin starts cleanly at `0.0.1` and pins the suite
   floor it was generated against.

## Consequences

* **Positive**: Generated plugins work out of the box with `pip install -e`,
  `pytest` at 100% line and branch coverage, `ruff` and `python -m pain001
  plugins show`.
* **Negative**: Plugins execute inside the host Python process without
  sandboxing; operators must review third-party plugin code before installation.
