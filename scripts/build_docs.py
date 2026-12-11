#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Build the static HTML user manual and API reference with warnings denied."""

from __future__ import annotations

import ast
import html
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"
LOADER_TEMPLATE = (
    ROOT
    / "{{cookiecutter.project_name}}"
    / "{{cookiecutter.module_name}}"
    / "__init__.py"
)
PROJECT = "pain001-plugin-template"
AUTHOR_FOOTER = (
    '© 2026 <a href="https://sebastienrousseau.com/" '
    'rel="author">Sebastien Rousseau</a>'
)
LINK_RE = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")
CODE_SPAN_RE = re.compile(r"`([^`]+)`")
HEADING_TAGS = {"# ": "h1", "## ": "h2", "### ": "h3"}


def _inline(text: str) -> str:
    escaped = html.escape(text, quote=False)
    with_code = CODE_SPAN_RE.sub(r"<code>\1</code>", escaped)
    return LINK_RE.sub(
        lambda m: f'<a href="{html.escape(m[2], quote=True)}">{m[1]}</a>',
        with_code,
    )


def _format_block_line(raw: str) -> str:
    if raw.startswith("<!--") or not raw.strip():
        return ""
    for prefix, tag in HEADING_TAGS.items():
        if raw.startswith(prefix):
            return f"<{tag}>{_inline(raw[len(prefix) :].strip())}</{tag}>"
    if raw.startswith(("- ", "* ")):
        return f"<p>&bull; {_inline(raw[2:].strip())}</p>"
    return f"<p>{_inline(raw.strip())}</p>"


def render_markdown(source: str) -> str:
    """Convert Markdown headings, bullets and fenced code blocks to HTML5."""
    out: list[str] = []
    in_code = False
    for raw in source.splitlines():
        if raw.startswith("```"):
            out.append("</code></pre>" if in_code else "<pre><code>")
            in_code = not in_code
        elif in_code:
            out.append(html.escape(raw))
        else:
            block = _format_block_line(raw)
            if block:
                out.append(block)
    return "\n".join(out)


def _page(title: str, body: str, nav: list[tuple[str, str]]) -> str:
    links = " | ".join(
        f'<a href="{html.escape(href, quote=True)}">{html.escape(label)}</a>'
        for label, href in nav
    )
    safe_title = html.escape(f"{title} - {PROJECT}")
    return (
        "<!DOCTYPE html>\n"
        '<html lang="en">\n<head>\n<meta charset="utf-8">\n'
        '<meta name="viewport" '
        'content="width=device-width, initial-scale=1">\n'
        f"<title>{safe_title}</title>\n</head>\n<body>\n"
        f"<nav>{links}</nav>\n<main>\n{body}\n</main>\n"
        f"<footer>{AUTHOR_FOOTER} &middot; {PROJECT}</footer>\n"
        "</body>\n</html>\n"
    )


def api_reference(loader_path: Path, warnings: list[str]) -> str:
    """Extract AST docstrings from the loader template and report gaps."""
    tree = ast.parse(loader_path.read_text(encoding="utf-8"))
    parts = ["<h1>Generated Loader API Reference</h1>"]
    mod_doc = ast.get_docstring(tree)
    if not mod_doc:
        warnings.append("module: missing docstring")
    parts.append(f"<p>{html.escape(mod_doc or '')}</p>")
    for node in ast.walk(tree):
        if isinstance(
            node, (ast.ClassDef, ast.FunctionDef)
        ) and not node.name.startswith("_"):
            doc = ast.get_docstring(node)
            if not doc:
                warnings.append(f"{node.name}: missing docstring")
            parts.append(f"<h2><code>{html.escape(node.name)}</code></h2>")
            parts.append(f"<p>{html.escape(doc or '')}</p>")
    return "\n".join(parts)


def verify_author_links(site_dir: Path) -> list[str]:
    """Return HTML files under site_dir missing the required author footer."""
    return [
        path.relative_to(site_dir).as_posix()
        for path in sorted(site_dir.rglob("*.html"))
        if AUTHOR_FOOTER not in path.read_text(encoding="utf-8")
    ]


def _sources(root: Path) -> list[tuple[str, str, Path]]:
    skip = {root / "docs" / "readme-template.md"}
    docs = sorted((root / "docs").glob("*.md")) + sorted(
        (root / "docs" / "adr").glob("*.md")
    )
    items = [("Overview", "index.html", root / "README.md")]
    for path in docs:
        if path not in skip:
            items.append((path.stem, f"{path.stem.lower()}.html", path))
    return items


def build(*, strict: bool = False) -> int:
    """Render the manual and API docs into SITE and enforce strict checks."""
    SITE.mkdir(parents=True, exist_ok=True)
    sources = _sources(ROOT)
    nav = [(label, out) for label, out, _ in sources] + [("API", "api.html")]
    warnings: list[str] = []
    for label, out, src in sources:
        body = render_markdown(src.read_text(encoding="utf-8"))
        (SITE / out).write_text(_page(label, body, nav), encoding="utf-8")
    api_html = api_reference(LOADER_TEMPLATE, warnings)
    (SITE / "api.html").write_text(
        _page("API", api_html, nav), encoding="utf-8"
    )
    for missing in verify_author_links(SITE):
        warnings.append(f"missing author link: {missing}")
    if strict and warnings:
        for item in warnings:
            print(f"WARNING: {item}", file=sys.stderr)
        return 1
    print(f"Built {len(nav)} HTML manual pages in {SITE}")
    return 0


def main(argv: list[str] | None = None) -> int:
    """CLI entry point for building the HTML manual."""
    args = sys.argv[1:] if argv is None else argv
    return build(strict="--strict" in args)


if __name__ == "__main__":
    raise SystemExit(main())
