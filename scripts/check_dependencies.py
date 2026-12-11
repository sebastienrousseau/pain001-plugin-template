#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Hold repository dependencies to a committed baseline that only shrinks."""

from __future__ import annotations

import json
import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASELINE = ROOT / "dependency-baseline.json"
INVENTORY = ROOT / "docs" / "DEPENDENCIES.md"

USES_RE = re.compile(r"^\s*(?:-\s*)?uses:\s*([^@\s#]+)", re.MULTILINE)
FROM_RE = re.compile(r"^\s*FROM\s+(?:--\S+\s+)*([^\s@:]+)", re.MULTILINE)
REQ_RE = re.compile(r"^([A-Za-z0-9_.-]+)==", re.MULTILINE)


def _read(path: Path) -> str:
    return path.read_text(encoding="utf-8") if path.is_file() else ""


def _locked_python(root: Path) -> set[str]:
    lock = tomllib.loads(_read(root / "poetry.lock") or "[metadata]")
    names = {pkg["name"].lower() for pkg in lock.get("package", [])}
    for txt in sorted((root / "requirements").glob("*.txt")):
        names.update(m.lower() for m in REQ_RE.findall(_read(txt)))
    return names


def _actions(root: Path) -> set[str]:
    refs: set[str] = set()
    for wf in sorted((root / ".github").rglob("*.y*ml")):
        refs.update(
            m for m in USES_RE.findall(_read(wf)) if not m.startswith("./")
        )
    return refs


def _images(root: Path) -> set[str]:
    found: set[str] = set()
    for df in sorted(root.rglob("*Dockerfile*")):
        found.update(FROM_RE.findall(_read(df)))
    return found


def current_inventory(root: Path = ROOT) -> dict[str, list[str]]:
    """Collect sorted dependency lists by category."""
    return {
        "actions": sorted(_actions(root)),
        "images": sorted(_images(root)),
        "python": sorted(_locked_python(root)),
    }


def direct_dependencies(root: Path = ROOT) -> set[str]:
    """Return direct Python package names declared in pyproject.toml."""
    poetry = tomllib.loads(_read(root / "pyproject.toml"))["tool"]["poetry"]
    names = set(poetry.get("dependencies", {})) - {"python"}
    for group in poetry.get("group", {}).values():
        names.update(group.get("dependencies", {}))
    return {name.lower() for name in names}


def undocumented_direct(root: Path = ROOT) -> list[str]:
    """Return direct dependencies absent from docs/DEPENDENCIES.md."""
    inv = _read(root / "docs" / "DEPENDENCIES.md")
    documented = {
        m.lower() for m in re.findall(r"^\|\s*`([^`]+)`\s*\|", inv, re.M)
    }
    return sorted(direct_dependencies(root) - documented)


def _added_items(
    now: dict[str, list[str]], base: dict[str, list[str]]
) -> list[str]:
    found: list[str] = []
    for kind, items in now.items():
        allowed = set(base.get(kind, []))
        for item in sorted(set(items) - allowed):
            found.append(f"{kind}: {item}")
    return found


def _report_errors(prefix: str, items: list[str]) -> int:
    for item in items:
        print(f"ERROR: {prefix}: {item}", file=sys.stderr)
    return 1 if items else 0


def main(argv: list[str] | None = None) -> int:
    """Check or update dependency-baseline.json."""
    args = sys.argv[1:] if argv is None else argv
    now = current_inventory(ROOT)
    if _report_errors("undocumented direct dep", undocumented_direct(ROOT)):
        return 1
    if "--update" in args:
        BASELINE.write_text(json.dumps(now, indent=2) + "\n")
        print("Updated dependency-baseline.json")
        return 0
    added = _added_items(now, json.loads(_read(BASELINE) or "{}"))
    if _report_errors("new unbaselined dependency", added):
        return 1
    print("OK: dependencies within committed baseline")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
