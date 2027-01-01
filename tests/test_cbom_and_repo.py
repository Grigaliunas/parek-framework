#!/usr/bin/env python3
"""CBOM example, control matrix, and RACI table checks."""

from __future__ import annotations

import csv
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CBOM_PATH = ROOT / "templates" / "cbom-example.cdx.json"
MATRIX_PATH = ROOT / "templates" / "control-evidence-matrix.csv"
RACI_PATH = ROOT / "part3" / "14-raci.md"

CBOM_SERIAL_UUID = "3e671687-395b-41f5-a30f-a58921a69b79"
UUID_IN_URN_RE = re.compile(
    r"urn:cdx:([0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})/",
    re.IGNORECASE,
)


def load_cbom() -> dict:
    with CBOM_PATH.open(encoding="utf-8") as fh:
        return json.load(fh)


def protocol_components(bom: dict) -> list[dict]:
    out: list[dict] = []
    for comp in bom.get("components", []):
        crypto = comp.get("cryptoProperties") or {}
        if crypto.get("assetType") == "protocol":
            out.append(comp)
    return out


class TestCbomExample(unittest.TestCase):
    def test_cipher_suites_are_objects(self) -> None:
        bom = load_cbom()
        suites_found = 0
        for comp in protocol_components(bom):
            props = (comp.get("cryptoProperties") or {}).get("protocolProperties") or {}
            for suite in props.get("cipherSuites") or []:
                suites_found += 1
                self.assertIsInstance(suite, dict, "cipherSuite must be an object")
                self.assertIn("name", suite)
                self.assertIsInstance(suite.get("algorithms"), list)
                self.assertIsInstance(suite.get("identifiers"), list)
                for ident in suite.get("identifiers") or []:
                    self.assertIsInstance(ident, str)
        self.assertGreater(suites_found, 0, "expected at least one cipher suite")

    def test_x25519mlkem768_recorded(self) -> None:
        raw = CBOM_PATH.read_text(encoding="utf-8")
        self.assertIn("X25519MLKEM768", raw)
        bom = load_cbom()
        crypto_refs: list[str] = []
        for comp in protocol_components(bom):
            props = (comp.get("cryptoProperties") or {}).get("protocolProperties") or {}
            crypto_refs.extend(props.get("cryptoRefArray") or [])
        self.assertIn("crypto:x25519mlkem768:hybrid-ke", crypto_refs)

    def test_bom_link_not_self_referential(self) -> None:
        bom = load_cbom()
        serial = bom.get("serialNumber", "")
        self.assertIn(CBOM_SERIAL_UUID, serial)
        ext = bom.get("externalReferences") or []
        bom_refs = [e for e in ext if e.get("type") == "bom"]
        self.assertTrue(bom_refs, "expected externalReferences bom entry")
        for ref in bom_refs:
            url = ref.get("url", "")
            match = UUID_IN_URN_RE.search(url)
            self.assertIsNotNone(match, f"expected urn:cdx UUID in {url}")
            linked_uuid = match.group(1).lower()
            self.assertNotEqual(
                linked_uuid,
                CBOM_SERIAL_UUID.lower(),
                "BOM-Link must not point at the CBOM serialNumber UUID",
            )

    def test_metadata_tool_version(self) -> None:
        bom = load_cbom()
        tools = (bom.get("metadata") or {}).get("tools") or []
        versions = [t.get("version") for t in tools if t.get("name") == "cbom-example"]
        self.assertIn("0.4", versions)

    def test_algorithm_primitives_are_cyclonedx_enums(self) -> None:
        allowed = {
            "drbg",
            "mac",
            "block-cipher",
            "stream-cipher",
            "signature",
            "hash",
            "pke",
            "xof",
            "kdf",
            "key-agree",
            "kem",
            "ae",
            "combiner",
            "other",
            "unknown",
        }
        bom = load_cbom()
        for comp in bom.get("components", []):
            props = (comp.get("cryptoProperties") or {}).get("algorithmProperties") or {}
            primitive = props.get("primitive")
            if primitive is None:
                continue
            self.assertIn(primitive, allowed, f"{comp.get('name')}: invalid primitive {primitive}")


class TestControlEvidenceMatrix(unittest.TestCase):
    def test_matrix_parses_with_obligation_types(self) -> None:
        self.assertTrue(MATRIX_PATH.is_file())
        with MATRIX_PATH.open(encoding="utf-8", newline="") as fh:
            reader = csv.DictReader(fh)
            rows = list(reader)
        self.assertIn("obligation_type", reader.fieldnames or [])
        types = {row["obligation_type"] for row in rows}
        self.assertIn("binding_legal", types)
        self.assertIn("parek_recommendation", types)


class TestRaciMatrix(unittest.TestCase):
    def _parse_raci_table(self) -> list[list[str]]:
        text = RACI_PATH.read_text(encoding="utf-8")
        lines = text.splitlines()
        table_lines: list[str] = []
        in_table = False
        for line in lines:
            if line.strip().startswith("|") and "BoD" in line and "CISO" in line:
                in_table = True
            if in_table:
                if not line.strip().startswith("|"):
                    break
                table_lines.append(line)
        self.assertGreaterEqual(len(table_lines), 3, "RACI table not found")
        data_rows = table_lines[2:]
        parsed: list[list[str]] = []
        for row in data_rows:
            cells = [c.strip() for c in row.strip().strip("|").split("|")]
            parsed.append(cells)
        return parsed

    def test_exactly_one_accountable_per_row(self) -> None:
        rows = self._parse_raci_table()
        for cells in rows:
            if len(cells) < 2:
                continue
            label = cells[0]
            roles = cells[1:]
            a_count = sum(1 for code in roles if code.upper() == "A")
            self.assertEqual(
                a_count,
                1,
                f"row {label!r} must have exactly one A, found {a_count}",
            )


if __name__ == "__main__":
    unittest.main()