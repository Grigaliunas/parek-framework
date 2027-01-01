#!/usr/bin/env python3
"""Canonical Quantum-Adjusted Risk Score (QARS) calculator for PAREK / pqc.lt.

Formula (aligned with https://www.pqc.lt):

    QARS_linear =
        w1 * min(T_shelf / T_threat, 2.0)
      + w2 * min(T_migration / T_buffer, 2.0)
      + w3 * Data_Sensitivity
      + w4 * Exposure_Surface
      + w5 * Compliance_Penalty

    QARS_linear is clamped to [0, 1].

    If any Lithuanian high-risk criterion (55.4.1–55.4.5) applies, the final
    QARS is floored at 0.65 AFTER the linear score is computed (hard floor,
    not an additive term).

Default parameters (pqc.lt):
    T_threat = 12 years, T_buffer = 3 years
    weights  = 0.30 / 0.20 / 0.25 / 0.15 / 0.10

Risk bands (contiguous):
    Low    : QARS < 0.35
    Medium : 0.35 <= QARS < 0.65
    High   : QARS >= 0.65
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
from dataclasses import asdict, dataclass
from typing import Iterable, Optional, Sequence

DEFAULT_T_THREAT = 12.0
DEFAULT_T_BUFFER = 3.0
DEFAULT_WEIGHTS = (0.30, 0.20, 0.25, 0.15, 0.10)
HIGH_RISK_FLOOR = 0.65
RATIO_CAP = 2.0


@dataclass(frozen=True)
class QarsResult:
    qars: float
    qars_linear: float
    band: str
    lt_high_risk_override: bool
    shelf_ratio: float
    migration_ratio: float


class QarsError(ValueError):
    """Raised when QARS inputs are invalid."""


def _clamp(value: float, lo: float, hi: float) -> float:
    return max(lo, min(hi, value))


def risk_band(qars: float) -> str:
    """Return contiguous risk band for a final QARS value."""
    if qars < 0.35:
        return "Low"
    if qars < 0.65:
        return "Medium"
    return "High"


def compute_qars(
    *,
    shelf_life: float,
    migration: float,
    sensitivity: float,
    exposure: float,
    compliance: float,
    t_threat: float = DEFAULT_T_THREAT,
    t_buffer: float = DEFAULT_T_BUFFER,
    weights: Sequence[float] = DEFAULT_WEIGHTS,
    lt_high_risk: bool = False,
) -> QarsResult:
    """Compute the canonical QARS score.

    Args:
        shelf_life: Required confidentiality window in years (T_shelf).
        migration: Estimated migration duration in years (T_migration).
        sensitivity: Data sensitivity score in [0, 1].
        exposure: Exposure surface score in [0, 1].
        compliance: Compliance penalty in [0, 1] (typically 0 or 0.2).
        t_threat: Forecast years until CRQC (default 12). Must be > 0.
        t_buffer: Policy buffer years (default 3). Must be > 0.
        weights: Five weights summing notionally to 1.0.
        lt_high_risk: If True, apply Lithuanian hard floor of 0.65 after scoring.

    Returns:
        QarsResult with linear score, final score, band and capped ratios.

    Raises:
        QarsError: if T_threat or T_buffer is <= 0, or weights length != 5.
    """
    if t_threat <= 0:
        raise QarsError(
            "T_threat must be > 0 (no division by zero); refresh the CRQC "
            "threat horizon before scoring."
        )
    if t_buffer <= 0:
        raise QarsError("T_buffer must be > 0.")
    if len(weights) != 5:
        raise QarsError("weights must contain exactly five values (w1..w5).")

    w1, w2, w3, w4, w5 = (float(w) for w in weights)

    shelf_ratio = min(float(shelf_life) / float(t_threat), RATIO_CAP)
    migration_ratio = min(float(migration) / float(t_buffer), RATIO_CAP)

    qars_linear = (
        w1 * shelf_ratio
        + w2 * migration_ratio
        + w3 * float(sensitivity)
        + w4 * float(exposure)
        + w5 * float(compliance)
    )
    qars_linear = _clamp(qars_linear, 0.0, 1.0)

    # Lithuanian legal high-risk criteria are a hard floor applied AFTER base scoring.
    qars = max(qars_linear, HIGH_RISK_FLOOR) if lt_high_risk else qars_linear
    qars = _clamp(qars, 0.0, 1.0)

    return QarsResult(
        qars=qars,
        qars_linear=qars_linear,
        band=risk_band(qars),
        lt_high_risk_override=bool(lt_high_risk),
        shelf_ratio=shelf_ratio,
        migration_ratio=migration_ratio,
    )


def _parse_bool(value: str) -> bool:
    return str(value).strip().lower() in {"1", "true", "yes", "y", "t"}


def score_row(row: dict) -> dict:
    """Score one CSV/dict row; returns a serialisable result dict."""
    result = compute_qars(
        shelf_life=float(row["shelf_life"]),
        migration=float(row["migration"]),
        sensitivity=float(row["sensitivity"]),
        exposure=float(row["exposure"]),
        compliance=float(row.get("compliance", 0.0)),
        t_threat=float(row.get("t_threat", DEFAULT_T_THREAT)),
        t_buffer=float(row.get("t_buffer", DEFAULT_T_BUFFER)),
        lt_high_risk=_parse_bool(row.get("lt_high_risk", "false")),
    )
    out = asdict(result)
    out["asset_id"] = row.get("asset_id", "")
    return out


def score_csv(path: str) -> list[dict]:
    with open(path, newline="", encoding="utf-8") as fh:
        reader = csv.DictReader(fh)
        return [score_row(row) for row in reader]


def _build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="qars_calc.py",
        description="Compute PAREK / pqc.lt Quantum-Adjusted Risk Scores (QARS).",
    )
    sub = p.add_subparsers(dest="command", required=True)

    single = sub.add_parser("score", help="Score a single asset from CLI flags.")
    single.add_argument("--shelf-life", type=float, required=True)
    single.add_argument("--migration", type=float, required=True)
    single.add_argument("--sensitivity", type=float, required=True)
    single.add_argument("--exposure", type=float, required=True)
    single.add_argument("--compliance", type=float, default=0.0)
    single.add_argument("--t-threat", type=float, default=DEFAULT_T_THREAT)
    single.add_argument("--t-buffer", type=float, default=DEFAULT_T_BUFFER)
    single.add_argument("--lt-high-risk", action="store_true")
    single.add_argument("--json", action="store_true", help="Emit JSON.")

    batch = sub.add_parser("csv", help="Score assets from a CSV template.")
    batch.add_argument("path", help="Path to qars-input CSV.")
    batch.add_argument("--json", action="store_true", help="Emit JSON array.")

    return p


def main(argv: Optional[Iterable[str]] = None) -> int:
    args = _build_parser().parse_args(list(argv) if argv is not None else None)

    try:
        if args.command == "score":
            result = compute_qars(
                shelf_life=args.shelf_life,
                migration=args.migration,
                sensitivity=args.sensitivity,
                exposure=args.exposure,
                compliance=args.compliance,
                t_threat=args.t_threat,
                t_buffer=args.t_buffer,
                lt_high_risk=args.lt_high_risk,
            )
            payload = asdict(result)
            if args.json:
                print(json.dumps(payload, indent=2))
            else:
                print(
                    f"QARS={result.qars:.3f}  linear={result.qars_linear:.3f}  "
                    f"band={result.band}  lt_override={result.lt_high_risk_override}"
                )
            return 0

        if args.command == "csv":
            rows = score_csv(args.path)
            if args.json:
                print(json.dumps(rows, indent=2))
            else:
                writer = csv.DictWriter(sys.stdout, fieldnames=list(rows[0].keys()) if rows else [])
                if rows:
                    writer.writeheader()
                    writer.writerows(rows)
            return 0
    except QarsError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    except (KeyError, ValueError) as exc:
        print(f"error: invalid input: {exc}", file=sys.stderr)
        return 2

    return 1


if __name__ == "__main__":
    sys.exit(main())
