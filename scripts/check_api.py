#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Check generated plugin template public API for breaking changes via AST.

In-house stdlib griffe-equivalent check pinning the generated plugin contract.
"""

from __future__ import annotations

import ast
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TEMPLATE_INIT = (
    ROOT
    / "{{cookiecutter.project_name}}"
    / "{{cookiecutter.module_name}}"
    / "__init__.py"
)
BASELINE = ROOT / "api-baseline.json"


def _signature(func: ast.FunctionDef) -> list[str]:
    args = func.args
    pos = [a.arg for a in args.posonlyargs + args.args if a.arg != "self"]
    defaults_offset = len(pos) - len(args.defaults)
    return [
        f"{name}=" if idx >= defaults_offset else name
        for idx, name in enumerate(pos)
    ]


def _walk_public(
    node: ast.AST, prefix: str, out: dict[str, list[str]]
) -> None:
    for child in ast.iter_child_nodes(node):
        if isinstance(child, ast.ClassDef) and not child.name.startswith("_"):
            qual = f"{prefix}.{child.name}"
            out[qual] = ["class"]
            _walk_public(child, qual, out)
        elif isinstance(child, ast.FunctionDef) and not child.name.startswith(
            "_"
        ):
            out[f"{prefix}.{child.name}"] = _signature(child)


def extract_api(source_path: Path = TEMPLATE_INIT) -> dict[str, list[str]]:
    """Extract public classes and methods from the generated loader module."""
    surface: dict[str, list[str]] = {}
    tree = ast.parse(source_path.read_text(encoding="utf-8"))
    _walk_public(tree, "plugin", surface)
    return dict(sorted(surface.items()))


def diff_api(
    baseline: dict[str, list[str]], current: dict[str, list[str]]
) -> list[str]:
    """Return breaking removals or incompatible signature changes."""
    issues: list[str] = []
    for symbol, old_sig in sorted(baseline.items()):
        if symbol not in current:
            issues.append(f"removed public symbol: {symbol}")
        elif current[symbol] != old_sig:
            issues.append(
                f"changed signature for {symbol}: "
                f"{old_sig} -> {current[symbol]}"
            )
    return issues


def main(argv: list[str] | None = None) -> int:
    """Update or verify api-baseline.json against TEMPLATE_INIT."""
    args = sys.argv[1:] if argv is None else argv
    current = extract_api(TEMPLATE_INIT)
    if "--update" in args:
        BASELINE.write_text(json.dumps(current, indent=2) + "\n")
        print(f"Wrote API baseline ({len(current)} symbols)")
        return 0
    baseline = json.loads(BASELINE.read_text(encoding="utf-8"))
    issues = diff_api(baseline, current)
    for issue in issues:
        print(f"BREAKING: {issue}", file=sys.stderr)
    if issues:
        return 1
    print(f"OK: public API compatible ({len(current)} symbols checked)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
