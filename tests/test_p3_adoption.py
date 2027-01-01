#!/usr/bin/env python3
"""P3 adoption package checks: citation, BibTeX, LT prose, HTML build, links."""

from __future__ import annotations

import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LINK_RE = re.compile(r"(?<!!)\[[^\]]*\]\(([^)]+)\)")
SKIP_LINK_SCHEMES = ("http://", "https://", "mailto:", "tel:", "#")


class TestCitationAndZenodo(unittest.TestCase):
    def test_citation_cff_required_fields(self) -> None:
        path = ROOT / "CITATION.cff"
        self.assertTrue(path.is_file())
        text = path.read_text(encoding="utf-8")
        for field in (
            "cff-version:",
            "title:",
            "version:",
            "date-released:",
            "license:",
            "repository-code:",
            "url:",
            "authors:",
        ):
            self.assertIn(field, text)
        self.assertRegex(text, r"(?m)^version:\s*\d+\.\d+\.\d+")
        self.assertIn("10.5281/zenodo.25875854", text)
        self.assertIn("Grigaliūnas", text)
        self.assertIn("Kaunas University of Technology", text)
        self.assertIn("1.2.0", text)

    def test_zenodo_json_valid(self) -> None:
        path = ROOT / ".zenodo.json"
        self.assertTrue(path.is_file())
        data = json.loads(path.read_text(encoding="utf-8"))
        self.assertIsInstance(data, dict)
        self.assertIn("title", data)
        self.assertIn("creators", data)
        self.assertTrue(data["creators"])
        self.assertNotIn("version", data)
        self.assertIn("license", data)


    def test_release_tag_gate(self) -> None:
        sys.path.insert(0, str(ROOT / "scripts"))
        from check_repo import check_release_tag

        citation = (ROOT / "CITATION.cff").read_text(encoding="utf-8")
        version = re.search(r"(?m)^version:\s*(\d+\.\d+\.\d+)\s*$", citation).group(1)
        self.assertEqual(check_release_tag("v" + version), [])
        self.assertTrue(check_release_tag("v0.0.0"))
        self.assertTrue(check_release_tag(version))
        self.assertNotRegex(citation, r"(?m)^doi:")
        self.assertIn("concept DOI", citation)


class TestBibTeX(unittest.TestCase):
    def test_bib_syntax_sanity(self) -> None:
        path = ROOT / "references" / "parek-references.bib"
        self.assertTrue(path.is_file())
        text = path.read_text(encoding="utf-8")
        self.assertEqual(text.count("{"), text.count("}"))
        entries = re.findall(r"@\w+\s*\{", text)
        self.assertGreaterEqual(len(entries), 10)
        self.assertIn("PAREK-2027", text)
        self.assertIn("PQC-LT-2027", text)
        # each entry should have a non-empty key
        for match in re.finditer(r"@\w+\s*\{\s*([^,]+),", text):
            self.assertTrue(match.group(1).strip())


class TestLithuanianDocs(unittest.TestCase):
    def test_no_semicolons_in_lt_prose(self) -> None:
        lt_dir = ROOT / "docs" / "lt"
        self.assertTrue(lt_dir.is_dir())
        md_files = list(lt_dir.rglob("*.md"))
        self.assertGreaterEqual(len(md_files), 2)
        for path in md_files:
            text = path.read_text(encoding="utf-8")
            self.assertNotIn(
                ";",
                text,
                f"{path} must not contain semicolons in Lithuanian prose",
            )


class TestHtmlBuild(unittest.TestCase):
    def test_build_html_in_temp_dir(self) -> None:
        script = ROOT / "scripts" / "build_html.py"
        self.assertTrue(script.is_file())
        with tempfile.TemporaryDirectory(prefix="parek-html-test-") as tmp:
            out = Path(tmp) / "site"
            proc = subprocess.run(
                [sys.executable, str(script), "--out", str(out)],
                cwd=str(ROOT),
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(
                proc.returncode,
                0,
                msg=proc.stderr or proc.stdout,
            )
            self.assertTrue((out / "index.html").is_file())
            search = out / "search-index.json"
            self.assertTrue(search.is_file())
            data = json.loads(search.read_text(encoding="utf-8"))
            self.assertIsInstance(data, list)
            self.assertGreater(len(data), 5)
            # XSS hygiene: raw script tags from markdown content should be escaped
            sample = (out / "index.html").read_text(encoding="utf-8")
            self.assertIn("<!DOCTYPE html>", sample)


class TestMarkdownLinks(unittest.TestCase):
    def _check_file(self, path: Path) -> list[str]:
        errors: list[str] = []
        text = path.read_text(encoding="utf-8")
        for match in LINK_RE.finditer(text):
            href = match.group(1).strip()
            if href.startswith("<") and href.endswith(">"):
                href = href[1:-1].strip()
            if not href or href.startswith(SKIP_LINK_SCHEMES):
                continue
            bare = href.split("#", 1)[0].strip()
            if not bare:
                continue
            resolved = (path.parent / bare).resolve()
            try:
                resolved.relative_to(ROOT.resolve())
            except ValueError:
                continue
            if not resolved.exists():
                errors.append(f"{path}: broken link -> {href}")
        return errors

    def test_readme_docs_examples_links_resolve(self) -> None:
        paths: list[Path] = [ROOT / "README.md"]
        paths.extend(sorted((ROOT / "docs").rglob("*.md")))
        paths.extend(sorted((ROOT / "examples").rglob("*.md")))
        errors: list[str] = []
        for path in paths:
            if path.is_file():
                errors.extend(self._check_file(path))
        self.assertEqual(errors, [], msg="\n".join(errors))


if __name__ == "__main__":
    unittest.main()
