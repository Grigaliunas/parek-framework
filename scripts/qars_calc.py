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

    Where applicable, Lithuanian regulation classifies information systems
    meeting any criterion in 55.4.1-55.4.5 as high-risk. PAREK uses a
    methodological floor of 0.65 AFTER the linear score, not a numeric
    statutory requirement. An asset flag may inherit the classification of
    its applicable parent system. An unset flag means no floor was applied,
    not that legal applicability or classification has been assessed.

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
import math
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
    lt_policy_status: str = "unknown"
    qars_final: Optional[float] = None
    band_final: Optional[str] = None


class QarsError(ValueError):
    """Raised when QARS inputs are invalid."""


def _clamp(value: float, lo: float, hi: float) -> float:
    return max(lo, min(hi, value))


def _finite_number(value: object, label: str, minimum: float = 0.0,
                   maximum: Optional[float] = None, *, strictly_positive: bool = False) -> float:
    """Parse numeric API/CSV values, refusing invalid rather than inventing scores."""
    if isinstance(value, bool):
        raise QarsError(f"{label} must be a finite number, not a boolean.")
    try:
        number = float(value)
    except (ValueError, TypeError, OverflowError) as exc:
        raise QarsError(f"{label} must be a finite number.") from exc
    if not math.isfinite(number):
        raise QarsError(f"{label} must be a finite number.")
    if strictly_positive and number <= 0:
        raise QarsError(f"{label} must be > 0.")
    if number < minimum or (maximum is not None and number > maximum):
        interval = f"[{minimum}, {maximum}]" if maximum is not None else f">= {minimum}"
        raise QarsError(f"{label} must be in the allowed range {interval}.")
    return number


def _validated_weights(weights: Sequence[float]) -> tuple[float, ...]:
    try:
        if isinstance(weights, (str, bytes)) or len(weights) != 5:
            raise QarsError("weights must contain exactly five values (w1..w5).")
    except TypeError as exc:
        raise QarsError("weights must contain exactly five values (w1..w5).") from exc
    values = tuple(_finite_number(value, f"w{i}", maximum=1.0)
                   for i, value in enumerate(weights, start=1))
    if not math.isclose(sum(values), 1.0, rel_tol=0.0, abs_tol=1e-9):
        raise QarsError("weights must sum to 1.0 (absolute tolerance 1e-9).")
    return values


def risk_band(qars: float) -> str:
    """Return contiguous risk band for a final QARS value."""
    qars = _finite_number(qars, "QARS", maximum=1.0)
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
    lt_high_risk: Optional[bool] = None,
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
        weights: Five finite values in [0, 1], summing to 1.0.
        lt_high_risk: If True, apply PAREK's 0.65 policy floor after base scoring
            for an applicable high-risk system or its inherited asset flag.
            False records an explicit assessed-negative flag; None leaves the
            criteria assessment unknown. Unknown retains the base numeric score for
            compatibility, but the policy result is provisional.

    Returns:
        QarsResult with linear score, final score, band and capped ratios.

    Raises:
        QarsError: for nonfinite values, invalid ranges, weights or flags.
    """
    shelf_life = _finite_number(shelf_life, "T_shelf")
    migration = _finite_number(migration, "T_migration")
    sensitivity = _finite_number(sensitivity, "Data_Sensitivity", maximum=1.0)
    exposure = _finite_number(exposure, "Exposure_Surface", maximum=1.0)
    compliance = _finite_number(compliance, "Compliance_Penalty", maximum=1.0)
    t_threat = _finite_number(t_threat, "T_threat", strictly_positive=True)
    t_buffer = _finite_number(t_buffer, "T_buffer", strictly_positive=True)
    w1, w2, w3, w4, w5 = _validated_weights(weights)
    if lt_high_risk is not None and type(lt_high_risk) is not bool:
        raise QarsError("lt_high_risk must be a boolean or None (unknown).")

    shelf_ratio = min(shelf_life / t_threat, RATIO_CAP)
    migration_ratio = min(migration / t_buffer, RATIO_CAP)

    qars_linear = (
        w1 * shelf_ratio
        + w2 * migration_ratio
        + w3 * float(sensitivity)
        + w4 * float(exposure)
        + w5 * float(compliance)
    )
    qars_linear = _clamp(qars_linear, 0.0, 1.0)

    # The PAREK policy floor applies AFTER base scoring; it is not statutory arithmetic.
    qars = max(qars_linear, HIGH_RISK_FLOOR) if lt_high_risk else qars_linear
    qars = _clamp(qars, 0.0, 1.0)

    return QarsResult(
        qars=qars,
        qars_linear=qars_linear,
        band=risk_band(qars),
        lt_high_risk_override=bool(lt_high_risk),
        shelf_ratio=shelf_ratio,
        migration_ratio=migration_ratio,
        lt_policy_status="unknown" if lt_high_risk is None else "yes" if lt_high_risk else "no",
        qars_final=None if lt_high_risk is None else qars,
        band_final=None if lt_high_risk is None else risk_band(qars),
    )


def _parse_bool(value: object) -> Optional[bool]:
    if value is None:
        return None
    normalized = str(value).strip().lower()
    if normalized == "unknown":
        return None
    if normalized in {"1", "true", "yes", "y", "t"}:
        return True
    if normalized in {"0", "false", "no", "n", "f"}:
        return False
    raise QarsError("lt_high_risk must be true, false or unknown (or 1/0, yes/no).")


def score_row(row: dict) -> dict:
    """Score one CSV/dict row; returns a serialisable result dict."""
    weight_columns = [f"w{i}" for i in range(1, 6)]
    present = [key in row for key in weight_columns]
    if any(present) and not all(present):
        raise QarsError("Provide either all five weight columns (w1..w5) or none.")
    result = compute_qars(
        shelf_life=row["shelf_life"],
        migration=row["migration"],
        sensitivity=row["sensitivity"],
        exposure=row["exposure"],
        compliance=row.get("compliance", 0.0),
        t_threat=row.get("t_threat", DEFAULT_T_THREAT),
        t_buffer=row.get("t_buffer", DEFAULT_T_BUFFER),
        weights=[row[key] for key in weight_columns] if all(present) else DEFAULT_WEIGHTS,
        lt_high_risk=_parse_bool(row.get("lt_high_risk")),
    )
    out = asdict(result)
    out["asset_id"] = row.get("asset_id", "")
    return out


def score_csv(path: str) -> list[dict]:
    with open(path, newline="", encoding="utf-8") as fh:
        reader = csv.DictReader(fh, strict=True)
        headers = reader.fieldnames or []
        required = {"shelf_life", "migration", "sensitivity", "exposure"}
        if not required.issubset(headers):
            raise QarsError("CSV missing columns: " + ", ".join(sorted(required - set(headers))))
        if len(set(headers)) != len(headers) or any(not name for name in headers):
            raise QarsError("CSV contains duplicate or empty column names.")
        results = []
        for row in reader:
            if None in row or any(value is None for value in row.values()):
                raise QarsError(f"CSV line {reader.line_num}: unexpected number of fields.")
            try:
                results.append(score_row(row))
            except QarsError as exc:
                raise QarsError(f"CSV line {reader.line_num}: {exc}") from exc
        return results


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
    single.add_argument("--weights", type=float, nargs=5, default=DEFAULT_WEIGHTS,
                        metavar=("W1", "W2", "W3", "W4", "W5"),
                        help="Five [0,1] weights summing to 1.0 (default: standard profile).")
    policy = single.add_mutually_exclusive_group()
    policy.add_argument("--lt-high-risk", dest="lt_high_risk", action="store_true",
                        help="Apply PAREK's 0.65 floor for an applicable high-risk system/asset.")
    policy.add_argument("--lt-not-high-risk", dest="lt_high_risk", action="store_false",
                        help="Record an assessed-negative flag for applicable LT criteria.")
    single.set_defaults(lt_high_risk=None)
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
                weights=args.weights,
                lt_high_risk=args.lt_high_risk,
            )
            payload = asdict(result)
            if args.json:
                print(json.dumps(payload, indent=2))
            else:
                print(
                    f"QARS={result.qars:.3f}  linear={result.qars_linear:.3f}  "
                    f"band={result.band}  lt_override={result.lt_high_risk_override}  "
                    f"lt_policy_status={result.lt_policy_status}  "
                    f"final={'pending' if result.qars_final is None else f'{result.qars_final:.3f}'}"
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
    except (KeyError, ValueError, TypeError, OSError, csv.Error) as exc:
        print(f"error: invalid input: {exc}", file=sys.stderr)
        return 2

    return 1


if __name__ == "__main__":
    sys.exit(main())
