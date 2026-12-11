<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# Packaging Guide for Distribution Maintainers

This document provides downstream packagers with the metadata, build contract,
verification steps and policy guarantees for `pain001-plugin-template`.

## License grant

Both the `pain001-plugin-template` scaffold and the plugin skeleton it renders
are dual-licensed under `Apache-2.0 OR MIT`, at the recipient's option. See
[`LICENSE`](../LICENSE), [`LICENSE-APACHE`](../LICENSE-APACHE) and
[`LICENSE-MIT`](../LICENSE-MIT).

## Minimum-toolchain policy

| Dependency | Floor | CI matrix | Policy |
| :--- | :--- | :--- | :--- |
| Python | 3.11 | 3.11 to 3.14 (Linux, macOS) | Raised only by documented maintainer decision in [`docs/POLICIES.md`](POLICIES.md) |
| Cookiecutter | 2.6 | Locked in `poetry.lock` | Used to render `{{cookiecutter.project_name}}/` |

## Distribution model, static binaries (`musl`) and Repology status

* **Source-only scaffold**: `pain001-plugin-template` is a Cookiecutter project
  template (`package-mode = false`), distributed as signed source archives via
  GitHub Releases rather than PyPI wheels.
* **Static binaries (`musl`)**: Not applicable because the repository ships
  Jinja2/Cookiecutter template text and Python verification scripts rather than
  compiled native executables.
* **Repology tracking**: Not yet tracked in two or more downstream Linux
  distributions on Repology. Reference packaging manifests for staging the
  template directory live under [`pkg/`](../pkg/) (`debian`, `rpm`, `homebrew`,
  `nix`).

## Staged Unix installation (`GNUmakefile`)

Stage the Cookiecutter template tree and documentation under `PREFIX` and
`DESTDIR`:

```sh
make -f GNUmakefile PREFIX=/usr DESTDIR=/tmp/stage install
```

## Offline and reproducible builds

Verify deterministic source-archive generation with `SOURCE_DATE_EPOCH`:

```sh
make reproducible
```

Generate the CycloneDX 1.5 software bill of materials from `poetry.lock`:

```sh
make sbom
```

## Cryptographic verification

Release tags are signed (`KEYS.asc`) and GitHub Release tarballs carry SLSA
build provenance attestations (`gh attestation verify`). See
[`pkg/VERIFY.md`](../pkg/VERIFY.md) for verification commands.
