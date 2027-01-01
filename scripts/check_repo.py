#!/usr/bin/env python3
"""Repository hygiene checks for the PAREK framework (links, encoding, templates)."""

from __future__ import annotations

import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NB_HYPHEN = "\u2011"

LINK_RE = re.compile(r"(?<!!)\[[^\]]*\]\(([^)]+)\)")
FENCE_RE = re.compile(r"^```")

SKIP_LINK_SCHEMES = ("http://", "https://", "mailto:", "tel:", "#")


def fail(msg: str) -> None:
    print(f"ERROR: {msg}", file=sys.stderr)


def check_nb_hyphen_entire_file(path: Path, text: str) -> list[str]:
    errors: list[str] = []
    for lineno, line in enumerate(text.splitlines(), start=1):
        if NB_HYPHEN in line:
            errors.append(f"{path}:{lineno}: U+2011 non-breaking hyphen")
    return errors


def check_nb_hyphen_code_fences(path: Path, text: str) -> list[str]:
    errors: list[str] = []
    in_fence = False
    for lineno, line in enumerate(text.splitlines(), start=1):
        if FENCE_RE.match(line.strip()):
            in_fence = not in_fence
            continue
        if in_fence and NB_HYPHEN in line:
            errors.append(f"{path}:{lineno}: U+2011 non-breaking hyphen in code fence")
    return errors


def resolve_markdown_link(source: Path, target: str) -> Path | None:
    target = target.strip()
    if not target or target.startswith(SKIP_LINK_SCHEMES):
        return None
    bare = target.split("#", 1)[0].strip()
    if not bare:
        return None
    resolved = (source.parent / bare).resolve()
    try:
        resolved.relative_to(ROOT.resolve())
    except ValueError:
        return None
    return resolved


def check_markdown_links(path: Path) -> list[str]:
    errors: list[str] = []
    text = path.read_text(encoding="utf-8")
    for match in LINK_RE.finditer(text):
        href = match.group(1).strip()
        if href.startswith("<") and href.endswith(">"):
            href = href[1:-1].strip()
        resolved = resolve_markdown_link(path, href)
        if resolved is None:
            continue
        if not resolved.exists():
            errors.append(f"{path}: broken link -> {href} (resolved {resolved})")
    return errors


def check_templates_json() -> list[str]:
    errors: list[str] = []
    for path in sorted(ROOT.glob("templates/*.json")) + sorted(
        ROOT.glob("templates/*.cdx.json")
    ):
        try:
            json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"{path}: invalid JSON: {exc}")
    return errors


def check_templates_csv() -> list[str]:
    errors: list[str] = []
    for path in sorted(ROOT.glob("templates/*.csv")):
        try:
            with path.open(encoding="utf-8", newline="") as fh:
                rows = list(csv.reader(fh))
        except csv.Error as exc:
            errors.append(f"{path}: invalid CSV: {exc}")
            continue
        if not rows:
            errors.append(f"{path}: empty CSV")
    return errors


def main() -> int:
    errors: list[str] = []

    scan_paths: list[Path] = []
    readme = ROOT / "README.md"
    if readme.is_file():
        scan_paths.append(readme)
    for sub in ("templates", "scripts"):
        scan_paths.extend(sorted((ROOT / sub).rglob("*")))
    scan_paths = [p for p in scan_paths if p.is_file()]

    for path in scan_paths:
        if path.suffix in {".png", ".jpg", ".pdf", ".tex", ".xz", ".pyc"}:
            continue
        if "__pycache__" in path.parts:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        errors.extend(check_nb_hyphen_entire_file(path, text))

    for path in sorted(ROOT.rglob("*.md")):
        if ".git" in path.parts:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        errors.extend(check_nb_hyphen_code_fences(path, text))
        errors.extend(check_markdown_links(path))

    errors.extend(check_templates_json())
    errors.extend(check_templates_csv())

    if errors:
        for err in errors:
            fail(err)
        print(f"\n{len(errors)} check(s) failed.", file=sys.stderr)
        return 1

    print("check_repo: OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())