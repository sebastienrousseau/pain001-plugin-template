# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Check the scaffold release and the generated plugin's core requirement."""

import os
import re
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def allowed_floors(version: str, *, strict_tag: bool = False) -> set[str]:
    """Return allowed pain001 floors (exact on tag, or patch-1 on branch)."""
    floors = {version}
    if not strict_tag:
        major, minor, patch = (int(p) for p in version.split("."))
        if patch > 0:
            floors.add(f"{major}.{minor}.{patch - 1}")
    return floors


def scaffold_version(*, strict_tag: bool = False) -> str:
    """Return the scaffold's version after checking its own floors."""
    project = tomllib.loads((ROOT / "pyproject.toml").read_text())["tool"][
        "poetry"
    ]
    version = project["version"]
    allowed = {
        f">={v},<1" for v in allowed_floors(version, strict_tag=strict_tag)
    }
    assert project["dependencies"]["pain001"] in allowed
    assert project["dependencies"]["python"] == ">=3.11,<4"
    return version


def check_generated(version: str, *, strict_tag: bool = False) -> None:
    """Refuse a generated plugin that does not require this core."""
    template = ROOT / "{{cookiecutter.project_name}}" / "pyproject.toml"
    generated = tomllib.loads(template.read_text())["project"]
    allowed = {
        f"pain001>={v},<1"
        for v in allowed_floors(version, strict_tag=strict_tag)
    }
    assert len(generated["dependencies"]) == 1
    assert generated["dependencies"][0] in allowed
    assert generated["requires-python"] == ">=3.11"
    assert generated["version"] == "0.0.1"


def check_documents(version: str) -> None:
    """Refuse a changelog, README, note or table naming another version."""
    assert f"## [{version}] - " in (ROOT / "CHANGELOG.md").read_text()
    readme = (ROOT / "README.md").read_text()
    assert f"Version {version}, in lockstep" in readme
    assert not re.search(r"\{\{[A-Z_]+\}\}", readme)
    assert (ROOT / "releases" / f"v{version}.md").is_file()
    support = (ROOT / "SUPPORT.md").read_text()
    assert f"| {version} (latest) |" in support


def main() -> None:
    """Refuse inconsistent scaffold and generated-plugin release metadata."""
    is_tag = os.environ.get("GITHUB_REF_TYPE") == "tag"
    version = scaffold_version(strict_tag=is_tag)
    check_generated(version, strict_tag=is_tag)
    check_documents(version)
    if is_tag:
        assert os.environ["GITHUB_REF_NAME"] == f"v{version}"
    print(f"scaffold and generated core requirement agree on {version}")


if __name__ == "__main__":
    main()
