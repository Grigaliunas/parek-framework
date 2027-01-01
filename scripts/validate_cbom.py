#!/usr/bin/env python3
"""Validate the shipped CBOM against the full, pinned official CycloneDX 1.6 schema.

The runtime CLI remains stdlib-only; this development check requires jsonschema.
Use --schema-dir to supply the pinned files offline, or --download to retrieve
those exact files from the immutable official specification commit.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from urllib.request import urlopen

from jsonschema import Draft7Validator, FormatChecker
from referencing import Registry, Resource

ROOT = Path(__file__).resolve().parents[1]
COMMIT = "55343ba19dee1785acf1ce9191540d5fd7b590db"
BASE_URL = f"https://raw.githubusercontent.com/CycloneDX/specification/{COMMIT}/schema/"
SHA256 = {
    "bom-1.6.schema.json": "3e92dddbc30cf7f6a02b80f0942b1a4cfd4fb1c26f1dfc4310afa9d613cafb93",
    "jsf-0.82.schema.json": "8bae002c25e723db7ee1f26afde680ae1a2b1a8f6b4b4b0fd65dc3becb090aae",
    "spdx.schema.json": "baa9d3bd1ed57b6751b0887edead6b5063ff53ff7429cf85d476c6c94af0166e",
}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--schema-dir", type=Path, required=True)
    parser.add_argument("--download", action="store_true")
    parser.add_argument("files", nargs="*", type=Path,
                        default=[ROOT / "templates" / "cbom-example.cdx.json"])
    args = parser.parse_args()
    if args.download:
        args.schema_dir.mkdir(parents=True, exist_ok=True)
    schemas = {}
    for filename, digest in SHA256.items():
        path = args.schema_dir / filename
        if not path.exists() and args.download:
            with urlopen(BASE_URL + filename, timeout=30) as response:
                raw = response.read(1024 * 1024 + 1)
            if hashlib.sha256(raw).hexdigest() != digest:
                parser.error(f"{filename}: downloaded schema digest mismatch")
            path.write_bytes(raw)
        raw = path.read_bytes()
        if hashlib.sha256(raw).hexdigest() != digest:
            parser.error(f"{filename}: schema digest mismatch")
        schemas[filename] = json.loads(raw)
    # No remote resolution: only the pinned resources are registered.
    registry = Registry().with_resources(
        (schema["$id"], Resource.from_contents(schema)) for schema in schemas.values()
    )
    validator = Draft7Validator(schemas["bom-1.6.schema.json"], registry=registry,
                                format_checker=FormatChecker())
    failed = False
    for path in args.files:
        errors = list(validator.iter_errors(json.loads(path.read_text(encoding="utf-8"))))
        if errors:
            failed = True
            for error in errors:
                location = "/".join(str(part) for part in error.absolute_path)
                print(f"{path}: {location}: {error.message}")
        else:
            print(f"{path}: PASS (CycloneDX 1.6, pinned schema {COMMIT})")
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
