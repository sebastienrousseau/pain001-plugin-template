# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""100% line and branch coverage tests for the Tier L3 scripts."""

from __future__ import annotations

import importlib.util
import json
import runpy
import subprocess
import sys
from pathlib import Path
from types import ModuleType

import pytest

ROOT = Path(__file__).resolve().parents[1]


def _load(name: str) -> ModuleType:
    spec = importlib.util.spec_from_file_location(
        name, ROOT / "scripts" / f"{name}.py"
    )
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


def test_build_docs_passes_and_catches_strict_warnings(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    mod = _load("build_docs")
    site = tmp_path / "site"
    monkeypatch.setattr(mod, "SITE", site)
    assert mod.main(["--strict"]) == 0
    assert mod.main([]) == 0
    bad_loader = tmp_path / "bad_loader.py"
    bad_loader.write_text("class Undoc:\n    def run(self):\n        pass\n")
    monkeypatch.setattr(mod, "LOADER_TEMPLATE", bad_loader)
    assert mod.main(["--strict"]) == 1
    assert mod.main([]) == 0
    (site / "broken.html").write_text("<html><body>no footer</body></html>")
    assert mod.verify_author_links(site) == ["broken.html"]
    assert mod.main(["--strict"]) == 1


def test_build_docs_runs_as_main(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(sys, "argv", ["build_docs.py"])
    with pytest.raises(SystemExit) as exc:
        runpy.run_path(
            str(ROOT / "scripts" / "build_docs.py"), run_name="__main__"
        )
    assert exc.value.code == 0


def test_check_links_passes_and_catches_errors(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    mod = _load("check_links")
    assert mod.main() == 0
    (tmp_path / ".git").mkdir()
    (tmp_path / ".venv").mkdir()
    (tmp_path / ".venv" / "ignored.md").write_text("[x](missing.md)\n")
    (tmp_path / "docs").mkdir()
    (tmp_path / "docs" / "readme-template.md").write_text("[x](missing.md)\n")
    doc = tmp_path / "README.md"
    doc.write_text(
        "<!-- comment -->\n"
        "[anchor](#top) [mail](mailto:test@example.com)\n"
        "[bad](nope.md) "
        "[suite](https://github.com/sebastienrousseau/pain001/blob/dev/x.md)\n"
        "[ok](https://github.com/sebastienrousseau/pain001/blob/main/x.md)\n"
    )
    monkeypatch.setattr(mod, "ROOT", tmp_path)
    assert mod.main() == 1
    with pytest.raises(SystemExit) as exc:
        runpy.run_path(
            str(ROOT / "scripts" / "check_links.py"), run_name="__main__"
        )
    assert exc.value.code == 0


def test_generate_sbom_writes_cyclonedx(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    mod = _load("generate_sbom")
    monkeypatch.setattr(mod, "DIST", tmp_path / "dist")
    assert mod.main() == 0
    data = json.loads(
        (tmp_path / "dist" / "pain001-plugin-template.cdx.json").read_text()
    )
    assert data["bomFormat"] == "CycloneDX"
    with pytest.raises(SystemExit) as exc:
        runpy.run_path(
            str(ROOT / "scripts" / "generate_sbom.py"), run_name="__main__"
        )
    assert exc.value.code == 0


def test_check_reproducible_builds_identical_archives(tmp_path: Path) -> None:
    repo = tmp_path / "repo"
    repo.mkdir()
    subprocess.run(["git", "init", "-q"], cwd=repo, check=True)
    regular = repo / "a.txt"
    regular.write_text("hello\n")
    exe = repo / "run.sh"
    exe.write_text("#!/bin/sh\necho hi\n")
    exe.chmod(0o755)
    vanished = repo / "vanished.txt"
    vanished.write_text("gone\n")
    subprocess.run(
        ["git", "add", "a.txt", "run.sh", "vanished.txt"], cwd=repo, check=True
    )
    vanished.unlink()
    mod = _load("check_reproducible")
    digest = mod.verify_reproducible(repo, 1700000000)
    assert len(digest) == 64
    with pytest.raises(SystemExit) as exc:
        runpy.run_path(
            str(ROOT / "scripts" / "check_reproducible.py"),
            run_name="__main__",
        )
    assert exc.value.code == 0


def test_check_api_update_check_and_breakage(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    mod = _load("check_api")
    src = tmp_path / "loader.py"
    base = tmp_path / "api.json"
    src.write_text(
        '"""Doc."""\n'
        "def _priv():\n    pass\n"
        "def helper(a, b=1):\n    pass\n"
        "class Loader:\n"
        "    x = 1\n"
        "    def _hidden(self):\n        pass\n"
        "    def load(self, path):\n        pass\n"
    )
    monkeypatch.setattr(mod, "TEMPLATE_INIT", src)
    monkeypatch.setattr(mod, "BASELINE", base)
    assert mod.main(["--update"]) == 0
    assert mod.main([]) == 0
    src.write_text(
        '"""Doc."""\nclass Loader:\n    def load(self):\n        pass\n'
    )
    assert mod.main([]) == 1
    monkeypatch.setattr(sys, "argv", ["check_api.py"])
    with pytest.raises(SystemExit) as exc:
        runpy.run_path(
            str(ROOT / "scripts" / "check_api.py"), run_name="__main__"
        )
    assert exc.value.code == 0


def test_check_dependencies_update_and_failures(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    mod = _load("check_dependencies")
    assert mod.main([]) == 0
    fake = tmp_path / "repo"
    (fake / ".github" / "workflows").mkdir(parents=True)
    (fake / "requirements").mkdir()
    (fake / "docs").mkdir()
    (fake / "pyproject.toml").write_text(
        '[tool.poetry]\nname = "x"\nversion = "0.0.1"\n'
        '[tool.poetry.dependencies]\npython = ">=3.11"\nfoo = ">=1"\n'
        '[tool.poetry.group.dev.dependencies]\nbar = ">=1"\n'
    )
    (fake / "poetry.lock").write_text(
        '[[package]]\nname = "foo"\nversion = "1.0"\n'
    )
    (fake / "requirements" / "fuzz.txt").write_text("atheris==2.3.0\n")
    (fake / "Dockerfile").write_text("FROM python:3.12-slim\n")
    (fake / ".github" / "workflows" / "ci.yml").write_text(
        "steps:\n  - uses: ./local\n  - uses: actions/checkout@abc\n"
    )
    (fake / "docs" / "DEPENDENCIES.md").write_text("| `foo` | main | why |\n")
    monkeypatch.setattr(mod, "ROOT", fake)
    monkeypatch.setattr(mod, "BASELINE", fake / "dependency-baseline.json")
    assert mod.main([]) == 1
    (fake / "docs" / "DEPENDENCIES.md").write_text(
        "| `foo` | main | why |\n| `bar` | dev | why |\n"
    )
    assert mod.main(["--update"]) == 0
    assert mod.main([]) == 0
    (fake / "requirements" / "fuzz.txt").write_text(
        "atheris==2.3.0\nextra-pkg==1.0.0\n"
    )
    assert mod.main([]) == 1
    monkeypatch.setattr(sys, "argv", ["check_dependencies.py"])
    with pytest.raises(SystemExit) as exc:
        runpy.run_path(
            str(ROOT / "scripts" / "check_dependencies.py"),
            run_name="__main__",
        )
    assert exc.value.code == 0
