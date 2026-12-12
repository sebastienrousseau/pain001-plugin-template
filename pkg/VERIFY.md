<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# Verifying Release Artifacts

Every `pain001-plugin-template` release publishes a deterministic source
archive, `SHA256SUMS`, a CycloneDX 1.5 SBOM and SLSA build provenance.

## 1. Verify SLSA build provenance

```sh
gh attestation verify pain001-plugin-template-0.0.98.tar.gz \
  --repo sebastienrousseau/pain001-plugin-template
```

## 2. Verify SHA-256 checksums

```sh
sha256sum --check SHA256SUMS
```

## 3. Verify signed git tags

Import [`KEYS.asc`](../KEYS.asc) and verify the annotated release tag:

```sh
git tag -v v0.0.98
```
