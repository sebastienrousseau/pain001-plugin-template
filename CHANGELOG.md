<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# Changelog

## [Unreleased]

## [0.0.98] - 2026-12-11

### Changed

- Release 0.0.98 in lockstep with the pain001 suite. The Cookiecutter template and generated loader plugin behaviour are unchanged.
- Upgrade `README.md` (`docs/readme-template.md`, `docs/readme-values.json` and `scripts/render_readme.py`) to remove the leftover template comment header, point the logo, `demo-0.0.98.gif` and manual badge at `pain001-plugin-template` dedicated endpoints (`cloudcdn.pro/pain001-plugin-template` and `https://sebastienrousseau.com/pain001-plugin-template/`), expand the ecosystem table to all 14 suite repositories, list six concrete capability rows alongside structured features, limitations and documentation tables, and append the author copyright link.
- Fold Dependabot update: `filelock` 4.3.2 to 4.3.3 in `poetry.lock` (#46).

## [0.0.97] - 2026-12-11

### Added

- Tier L3 portfolio compliance declaration (`.compliance.yml`), rendered HTML manual and AST API reference (`scripts/build_docs.py --strict`) deployed via GitHub Pages workflow (`.github/workflows/docs.yml`), link checking (`scripts/check_links.py`), architecture decision record (`docs/adr/0001-entry-point-plugin-scaffold.md`), migration guide (`docs/MIGRATION.md`) and packager guide (`docs/packaging.md`).
- `GNUmakefile` `PREFIX`/`DESTDIR` staged install contract, `pkg/` packaging recipes, CycloneDX 1.5 SBOM generator (`scripts/generate_sbom.py`), reproducible build check (`scripts/check_reproducible.py`), AST API breakage check (`scripts/check_api.py` and `api-baseline.json`), dependency baseline ratchet (`scripts/check_dependencies.py`, `dependency-baseline.json` and `docs/DEPENDENCIES.md`), ClusterFuzzLite integration (`.clusterfuzzlite/` and `.github/workflows/cflite-pr.yml`) and digest-pinned `.devcontainer/Dockerfile` CI smoke build.

### Changed

- Release 0.0.97 in lockstep with the pain001 suite. README logo and demo GIF load from `cloudcdn.pro`, with a minimum-toolchain policy table and link to the family implementation plan.

## [0.0.96] - 2026-12-08

### Changed

- Release 0.0.96 in lockstep with the pain001 suite. The template and
  the plugin it generates are unchanged.
- Require core pain001 0.0.96, in the scaffold, the plugin it
  generates, SUPPORT.md and the fuzz job; poetry.lock and
  requirements/fuzz.txt resolve its published artifacts; only
  pain001 moves in both.
- Suite Consistency pins the core's ecosystem check at `54a865e`, the
  pain001 0.0.96 release commit (was `0926936`, 0.0.95), identical to
  the output of pain001's `scripts/render_ecosystem_workflows.py`.

## [0.0.95] - 2026-12-06

### Changed

- Release 0.0.95 in lockstep with the pain001 suite. The template and
  the plugin it generates are unchanged.
- Require core pain001 0.0.95, in the scaffold, the plugin it
  generates, SUPPORT.md and the fuzz job; poetry.lock and
  requirements/fuzz.txt resolve its published artifacts; only
  pain001 moves in both.
- Suite Consistency pins the core's ecosystem check at `0926936`, the
  pain001 0.0.95 release commit (was `ab0d84c`, 0.0.94), regenerated
  from pain001's `scripts/render_ecosystem_workflows.py`.

## [0.0.94] - 2026-12-05

### Changed

- Release 0.0.94 in lockstep with the pain001 suite. The template and
  the plugin it generates are unchanged.
- Require core pain001 0.0.94, in the scaffold, the plugin it
  generates, SUPPORT.md and the fuzz job; poetry.lock and
  requirements/fuzz.txt resolve its published artifacts; only
  pain001 moves in both.
- filelock, a development dependency, moves from 4.3.1 to 4.3.2 in
  poetry.lock (Dependabot #41).
- Suite Consistency pins the core's ecosystem check at `ab0d84c`, the
  pain001 0.0.94 release commit (was `8d2058a`, 0.0.93), regenerated
  from pain001's `scripts/render_ecosystem_workflows.py`.

## [0.0.93] - 2026-12-04

### Changed

- Release 0.0.93 in lockstep with the pain001 suite. The template and
  the plugin it generates are unchanged.
- Require core pain001 0.0.93, in the scaffold, the plugin it
  generates, SUPPORT.md and the fuzz job; poetry.lock and
  requirements/fuzz.txt resolve its published artifacts; only
  pain001 moves in both.
- CITATION.cff, the scaffold's authors field and the SPDX headers of
  the complexity gate and its test name the maintainer's GitHub
  noreply address in place of the personal one, as the core already
  does. KEYS.asc is unchanged, so existing signed tags still verify.
- Suite Consistency pins the core's ecosystem check at `8d2058a`, the
  pain001 0.0.93 release commit (was `d1fa880`, 0.0.92), regenerated
  from pain001's `scripts/render_ecosystem_workflows.py`.

## [0.0.92] - 2026-12-03

### Changed

- `KEYS.asc` trusts a third maintainer signing key,
  `SHA256:YW6A305mrqvkDIkp1SY4E3K3kUlgnQx3vm3pSoYfu/0`
  (ECDSA P-256, held in Secretive on rousseau-mb-neo), which signs
  this release's commits and tag, so `git verify-tag` against
  `KEYS.asc` succeeds for them.
- Release 0.0.92 in lockstep with the pain001 suite. The template and
  the plugin it generates are unchanged.
- Require core pain001 0.0.92, in the scaffold, the plugin it
  generates, SUPPORT.md and the fuzz job; poetry.lock and
  requirements/fuzz.txt resolve its published artifacts. The core's
  pyyaml floor rises to 6.0.4, so pyyaml moves from 6.0.3 to 6.0.4 in
  both; nothing else moves.
- Suite Consistency pins the core's ecosystem check at `d1fa880`, the
  pain001 0.0.92 release commit (was `83de54e`, 0.0.91), regenerated
  from pain001's `scripts/render_ecosystem_workflows.py`. The check
  now retries a registry rate limit or timeout instead of failing.
- Dependencies, in place of Dependabot `#33` to `#36`:

  | Package | From | To | Where |
  | :--- | :--- | :--- | :--- |
  | ossf/scorecard-action | 2.5.0 | 2.6.0 | Scorecard workflow |
  | github/codeql-action/upload-sarif | 4.39.3 | 4.39.5 | Scorecard workflow |
  | ruff | 0.17.5 | 0.17.6 | poetry.lock, pre-commit hook (was 0.17.4) |
  | certifi | 2026.10.23 | 2026.11.20 | poetry.lock (advisory floor `>=2026.10.19` unchanged) |

  The template and the plugin it generates are unchanged.
- CI, the release and docs-lint workflows and the devcontainer install
  Poetry 2.5.2, the version the rest of the suite uses, in place of
  2.4.1; `poetry.lock` was already written by 2.5.1.

## [0.0.91] - 2026-11-25

### Changed

- Release 0.0.91 in lockstep with the pain001 suite. The template and
  the plugin it generates are unchanged.
- Require core pain001 0.0.91, in the scaffold, the plugin it
  generates, SUPPORT.md and the fuzz job; poetry.lock and
  requirements/fuzz.txt resolve its published artifacts and nothing
  else moves.
- Dependencies, in place of Dependabot `#29` to `#31`:

  | Package | From | To | Where |
  | :--- | :--- | :--- | :--- |
  | pain001 check-ecosystem action | 0.0.88 (`404ebb9`) | 0.0.91 (`83de54e`) | Suite Consistency workflow |
  | filelock | 4.2.10 | 4.3.1 | poetry.lock (transitive) |
  | complexipy | 8.3.0 | 9.0.0 | dev group (floor `>=9.0.0,<10`), poetry.lock |

  The Suite Consistency workflow is regenerated from pain001's
  `scripts/render_ecosystem_workflows.py`. complexipy 9 scores
  cognitive complexity differently: `compare` in
  `scripts/check_complexity.py` rose to 18, so it splits into
  `_regressions` and `_stale` instead of entering the baseline, which
  stays empty.

## [0.0.90] - 2026-11-16

### Changed

- Release 0.0.90 in lockstep with the pain001 suite. The template and
  the plugin it generates are unchanged apart from the core floor.
- Requires pain001 0.0.90 (floor `>=0.0.90,<1`, also in the generated
  plugin and the fuzz job), the suite version. The core's dependency
  floors are unchanged, so no other package moves in the lock.

## [0.0.89] - 2026-11-16

### Changed

- Release 0.0.89 in lockstep with the pain001 suite. The template and
  the plugin it generates are unchanged apart from the core floor.
- Requires pain001 0.0.89 (floor `>=0.0.89,<1`, also in the generated
  plugin and the fuzz job), the suite version. The lock moves click to
  8.5.1, the core's new floor.

## [0.0.88] - 2026-11-14

### Changed

- Release 0.0.88 in lockstep with the pain001 suite.
- Requires pain001 0.0.88 (floor `>=0.0.88,<1`, also in the generated
  plugin and the fuzz job), the suite version.
- Suite Consistency pins the core's ecosystem check at `404ebb9`, the
  pain001 0.0.88 release commit. Regenerated from pain001's
  `scripts/render_ecosystem_workflows.py`.
- Lock the dev tools at ruff 0.17.5 and filelock 4.2.10 (Dependabot #23
  and #24; ruff takes the newer patch release). Lockfile only; the
  manifest floors are unchanged.

## [0.0.87] - 2026-11-12

### Changed

- Release 0.0.87 in lockstep with the pain001 suite.
- Requires pain001 0.0.87 (floor `>=0.0.87,<1`, also in the generated
  plugin), the suite version.
- Suite Consistency no longer runs on another workflow's completion
  (`workflow_run`). It audits the family daily and on dispatch, as the
  core's does, since that trigger runs with the default branch's trust
  whatever started it. Regenerated from pain001's
  `scripts/render_ecosystem_workflows.py`.

### Fixed

- Suite Consistency pins the core's ecosystem check at `febcd0a`, which
  accepts the five pain001 SDK repositories as known members not yet
  released. From the 0.0.86 release until this change every scheduled
  run failed on them as undeclared repositories.
- The README comparison table reused pain001-mockbank's columns
  ("Standalone bank", "Synthetic tests") that do not describe a
  scaffold. It now compares what a generated plugin gets: a loader on
  the `pain001.loaders` entry point and tests gated at 100% line and
  branch coverage. `docs/COMPARISON.md` states the same scope.

### Added

- Atheris fuzzing of the example loader every generated plugin starts
  from (`fuzz/fuzz_example_loader.py`, `fuzz.yml`): on any file it raises
  `ValueError` or returns rows keyed by the header with text values, and
  `load_streaming` yields the same rows as `load` in bounded chunks.
  `tests/test_fuzz_harness.py` replays the seed corpus without Atheris.
- The README's Security section names the project's
  [OpenSSF Best Practices passing badge](https://www.bestpractices.dev/projects/16560),
  meeting the OpenSSF Best Practices silver criterion
  `documentation_achievements`.

## [0.0.86] - 2026-11-11

### Added

- Add issue forms, a pull request template, CITATION.cff and a
  markdownlint CI job (`docs-lint.yml`, configured in
  `.markdownlint-cli2.jsonc`).
- Hold the scaffold's scripts to 100% line and branch coverage
  (`tests/test_scripts.py`, pytest-cov, floor in `pyproject.toml`), and
  generated plugins to the same floor: their tests now cover every
  refusal path of the example loader, and `make check` fails if a
  rendered plugin drops below 100%.
- Run the README Quick Start verbatim in `tests/test_readme.py`, offline,
  in a throwaway virtual environment.
- Add a complexity gate (`make complexity`, part of `make check`):
  `scripts/check_complexity.py` holds every function in `scripts/`,
  `tests/` and the generated loader to cyclomatic 10, cognitive 15,
  Halstead difficulty 30 and 60 lines (500 per file) against
  `complexity-baseline.json`, which is empty and may only shrink;
  complexipy and ruff's C901 back it. Generated plugins lint with C901
  at 10 too.
- Complete the repository layout: `GOVERNANCE.md`, `SUPPORT.md`,
  `MAINTAINERS.md`, `DCO.txt` (which `dco.yml` already pointed at),
  `docs/ARCHITECTURE.md`, `.editorconfig`, a SHA-pinned
  `.pre-commit-config.yaml`, a devcontainer that ends in `make check`,
  and a codespell job beside markdownlint in `docs-lint.yml`
  (`make docs-lint`). `DEVELOPMENT.md` now maps every CI gate to its
  local command and covers the test layout and release model.
- Generated plugins start as complete repositories: a README, CHANGELOG,
  CONTRIBUTING, SECURITY and code of conduct, `.gitignore`,
  `.editorconfig` and a Dependabot configuration, checked by
  `tests/test_template.py` along with the absence of unrendered Jinja.
- `scripts/check_release.py` also requires `SUPPORT.md` to name the
  current version as the latest.
- The README follows the portfolio template exactly:
  `docs/readme-template.md` is byte-identical to it again (it had lost
  the header comment and the demo block, and pinned the build badge to
  `main`), and `.github/demo.gif`, rendered by `make demo` from
  `.github/demo.tape`, shows a render, the generated tests and core
  discovery. `tests/test_readme.py` checks the canonical sections in
  order, unresolved tokens and relative links.
- `tests/test_docs_links.py` checks that every relative link in every
  Markdown file resolves, generated-plugin files included, and that
  links into suite repositories name `main`. Ruff's D1 rules require a
  docstring on every public name in `scripts/` and in generated
  plugins.

### Changed

- Release 0.0.86 in lockstep with the pain001 suite and require core
  pain001 0.0.86; the locks resolve its published artifacts. The
  generated plugin requires it too.
- Every GitHub Action pin carries its release as a comment, and
  `SECURITY.md` states the supported versions, the private channels and
  the response goals the core states, with this scaffold's threat model.
- Split three functions that were over a ceiling, with no change in
  behaviour: `check_release.main` (cyclomatic 12), `render_readme.render`
  (92 lines) and the generated `ExampleLoader.load_streaming`
  (cyclomatic 12, now with `_check_headers` and `_check_width`).

### Fixed

- The authoring guide linked the core plugin contract on
  `feat/v0.0.71`, a branch deleted after its merge; it now links
  `main`.
- The Quick Start's last step, `pain001 plugins show example`, ran
  whichever `pain001` console script came first on `PATH`, which need
  not belong to the environment the plugin was installed in. It is now
  `python -m pain001 plugins show example`.

## [0.0.85] - 2026-11-10

### Changed

- Release 0.0.85 in lockstep with the pain001 suite and require core
  pain001 0.0.85; the locks resolve its published artifacts. The generated plugin requires it too.

### Fixed

- Generated plugins' CI ran its matrix on Python 3.10, which their
  `requires-python = ">=3.11"` refuses, so the first push of every new
  plugin failed to install it. The matrix is now 3.11 and 3.14, and
  `actions/setup-python` is pinned to the commit the scaffold's own CI
  uses (v7.1.0, was v7.0.0); tests hold both in place.

## [0.0.84] - 2026-11-09

### Added

- Audit all nine suite repositories and their publication channels daily and after publishing workflows, using the shared checker pinned to a core commit.

### Changed

- Release 0.0.84 with the suite and require core pain001 0.0.84. Regenerate dependency locks from the published core artifacts.

## [0.0.83] - 2026-11-09

- Require core pain001 0.0.83 in the scaffold and in generated plugins
  (`pain001>=0.0.83,<1`); `poetry.lock` moves only pain001. Nothing in
  the plugin contract changed: the core's 0.0.83 work is XML signing
  and signature verification.

## [0.0.82] - 2026-11-09

- Require core pain001 0.0.82 and Python 3.11 in the scaffold and generated
  plugins; verify generated dependency metadata against the suite version.
- Publish a signed source release with build provenance and complete asset
  checksums. Refresh pending pytest, hatchling and filelock updates.
- Scaffold an external loader with Cookiecutter, entry-point packaging,
  bounded streaming, text-preservation checks and generated tests.
- Verify real package installation and core plugin discovery in CI.
- Floor `certifi >= 2026.10.19` (PYSEC-2026-4320, GHSA-6q48-6c7w-9gw2)
  and, for the dev group, `filelock >= 4.2.1` (GHSA-9vhv-jxww-xfm5,
  GHSA-567q-5qvw-pf92, GHSA-v4x8-3wr5-3wq8). the scaffold now requires
  Python 3.11 and runs pip-audit on every CI leg.
- Move ruff to 0.17.3.

This first tagged release adopts the pain001 suite version by maintainer
decision. Generated third-party plugins retain their own initial version.
