#!/usr/bin/env python3
"""Repository hygiene checks for the PAREK framework (links, encoding, templates)."""

from __future__ import annotations

import argparse
import csv
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NB_HYPHEN = "\u2011"

LINK_RE = re.compile(r"(?<!!)\[[^\]]*\]\(([^)]+)\)")
FENCE_RE = re.compile(r"^```")

SKIP_LINK_SCHEMES = ("http://", "https://", "mailto:", "tel:", "#")

CITATION_REQUIRED = (
    "cff-version",
    "message",
    "title",
    "version",
    "date-released",
    "license",
    "repository-code",
    "url",
    "authors",
)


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


def _parse_simple_yaml_scalar_map(text: str) -> dict[str, str]:
    """Best-effort top-level key presence check for CITATION.cff (not a full YAML parser)."""
    keys: dict[str, str] = {}
    for line in text.splitlines():
        if not line or line.startswith(" ") or line.startswith("\t") or line.startswith("#"):
            continue
        if ":" not in line:
            continue
        key, _, rest = line.partition(":")
        key = key.strip()
        if key:
            keys[key] = rest.strip()
    return keys


def check_citation_and_zenodo() -> list[str]:
    errors: list[str] = []
    citation = ROOT / "CITATION.cff"
    zenodo = ROOT / ".zenodo.json"

    if not citation.is_file():
        errors.append("CITATION.cff: missing")
    else:
        text = citation.read_text(encoding="utf-8")
        keys = _parse_simple_yaml_scalar_map(text)
        for required in CITATION_REQUIRED:
            if required == "authors":
                if "authors:" not in text:
                    errors.append("CITATION.cff: missing required field authors")
            elif required not in keys:
                errors.append(f"CITATION.cff: missing required field {required}")
        if not re.fullmatch(r"\d+\.\d+\.\d+", keys.get("version", "")):
            errors.append("CITATION.cff: expected semver version")
        if "Grigaliūnas" not in text and "Grigaliunas" not in text:
            errors.append("CITATION.cff: expected author Grigaliūnas")

    if not zenodo.is_file():
        errors.append(".zenodo.json: missing")
    else:
        try:
            data = json.loads(zenodo.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f".zenodo.json: invalid JSON: {exc}")
        else:
            if not isinstance(data, dict):
                errors.append(".zenodo.json: root must be an object")
            else:
                for key in ("title", "creators", "license"):
                    if key not in data:
                        errors.append(f".zenodo.json: missing key {key}")
                if "version" in data:
                    errors.append(".zenodo.json: omit version so Zenodo can inherit the Git release tag.")
    return errors


def check_release_tag(tag: str) -> list[str]:
    """Reject publishing artifacts from a tag with different citation metadata."""
    citation = ROOT / "CITATION.cff"
    if not citation.is_file():
        return ["CITATION.cff: missing; cannot verify release tag"]
    version = _parse_simple_yaml_scalar_map(citation.read_text(encoding="utf-8")).get("version", "")
    if not re.fullmatch(r"\d+\.\d+\.\d+", version) or tag != "v" + version:
        return [f"Release tag {tag!r} does not match CITATION.cff version {version!r}."]
    return []


def check_bibtex() -> list[str]:
    errors: list[str] = []
    path = ROOT / "references" / "parek-references.bib"
    if not path.is_file():
        return [f"{path}: missing"]
    text = path.read_text(encoding="utf-8")
    if text.count("{") != text.count("}"):
        errors.append(f"{path}: unbalanced braces ({{ vs }})")
    entries = re.findall(r"@\w+\s*\{\s*[^,]+,", text)
    if len(entries) < 2:
        errors.append(f"{path}: expected multiple BibTeX entries, found {len(entries)}")
    if "PAREK-2027" not in text:
        errors.append(f"{path}: missing PAREK-2027 entry")
    if "PQC-LT-2027" not in text:
        errors.append(f"{path}: missing PQC-LT-2027 entry")
    citation = ROOT / "CITATION.cff"
    if citation.is_file():
        version = _parse_simple_yaml_scalar_map(citation.read_text(encoding="utf-8")).get("version", "")
        entry = re.search(r"(?ms)^@manual\{PAREK-2027,\s*(.*?)^\}", text)
        number = re.search(r"\bversion\s*=\s*\{([^}]+)\}", entry.group(1)) if entry else None
        if not number or number.group(1) != version:
            errors.append(f"{path}: PAREK-2027 version must match CITATION.cff ({version})")
    return errors


def check_lt_no_semicolons() -> list[str]:
    errors: list[str] = []
    lt_dir = ROOT / "docs" / "lt"
    if not lt_dir.is_dir():
        return ["docs/lt: missing directory"]
    for path in sorted(lt_dir.rglob("*.md")):
        text = path.read_text(encoding="utf-8")
        for lineno, line in enumerate(text.splitlines(), start=1):
            if ";" in line:
                errors.append(f"{path}:{lineno}: semicolon not allowed in docs/lt prose")
    return errors


def check_html_build() -> list[str]:
    errors: list[str] = []
    script = ROOT / "scripts" / "build_html.py"
    if not script.is_file():
        return ["scripts/build_html.py: missing"]
    with tempfile.TemporaryDirectory(prefix="parek-site-") as tmp:
        out = Path(tmp) / "site"
        proc = subprocess.run(
            [sys.executable, str(script), "--out", str(out)],
            cwd=str(ROOT),
            capture_output=True,
            text=True,
            check=False,
        )
        if proc.returncode != 0:
            errors.append(
                f"build_html.py failed ({proc.returncode}): {proc.stderr.strip() or proc.stdout.strip()}"
            )
            return errors
        index = out / "index.html"
        search = out / "search-index.json"
        if not index.is_file():
            errors.append("build_html.py: _site/index.html not produced")
        if not search.is_file():
            errors.append("build_html.py: search-index.json not produced")
        else:
            try:
                data = json.loads(search.read_text(encoding="utf-8"))
            except json.JSONDecodeError as exc:
                errors.append(f"search-index.json: invalid JSON: {exc}")
            else:
                if not isinstance(data, list) or not data:
                    errors.append("search-index.json: expected non-empty list")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--release-tag", help="Validate the actual tag against CITATION.cff.")
    args = parser.parse_args()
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
    errors.extend(check_citation_and_zenodo())
    if args.release_tag is not None:
        errors.extend(check_release_tag(args.release_tag))
    errors.extend(check_bibtex())
    errors.extend(check_lt_no_semicolons())
    errors.extend(check_html_build())

    # Deduplicate link errors that may appear twice
    uniq_errors: list[str] = []
    seen_err: set[str] = set()
    for err in errors:
        if err not in seen_err:
            seen_err.add(err)
            uniq_errors.append(err)
    errors = uniq_errors

    if errors:
        for err in errors:
            fail(err)
        print(f"\n{len(errors)} check(s) failed.", file=sys.stderr)
        return 1

    print("check_repo: OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
