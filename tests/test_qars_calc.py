#!/usr/bin/env python3
"""Unit tests for scripts/qars_calc.py (PAREK / pqc.lt canonical QARS)."""

from __future__ import annotations

import json
import math
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from qars_calc import (  # noqa: E402
    HIGH_RISK_FLOOR,
    QarsError,
    compute_qars,
    risk_band,
    score_csv,
    score_row,
)


class TestQarsCalc(unittest.TestCase):
    def test_pqc_lt_reference_vector(self) -> None:
        # https://www.pqc.lt reference: shelf=10, migration=2, sens=0.5,
        # exposure=0.5, compliance=0.2 → 0.603 with defaults T_threat=12, T_buffer=3.
        result = compute_qars(
            shelf_life=10,
            migration=2,
            sensitivity=0.5,
            exposure=0.5,
            compliance=0.2,
        )
        self.assertAlmostEqual(result.qars, 0.603, places=3)
        self.assertAlmostEqual(result.qars_linear, 0.603, places=3)
        self.assertEqual(result.band, "Medium")
        self.assertFalse(result.lt_high_risk_override)

    def test_ratio_capping_at_2(self) -> None:
        result = compute_qars(
            shelf_life=100,  # 100/12 ≈ 8.33 → capped at 2.0
            migration=20,  # 20/3 ≈ 6.67 → capped at 2.0
            sensitivity=1.0,
            exposure=1.0,
            compliance=1.0,
        )
        self.assertEqual(result.shelf_ratio, 2.0)
        self.assertEqual(result.migration_ratio, 2.0)
        # 0.30*2 + 0.20*2 + 0.25*1 + 0.15*1 + 0.10*1 = 1.30 → clamped to 1.0
        self.assertEqual(result.qars, 1.0)
        self.assertEqual(result.qars_linear, 1.0)
        self.assertEqual(result.band, "High")

    def test_final_score_clamped_to_unit_interval(self) -> None:
        low = compute_qars(
            shelf_life=0,
            migration=0,
            sensitivity=0,
            exposure=0,
            compliance=0,
        )
        self.assertGreaterEqual(low.qars, 0.0)
        self.assertLess(low.qars, 0.35)
        self.assertEqual(low.band, "Low")

    def test_t_threat_zero_raises(self) -> None:
        with self.assertRaises(QarsError) as ctx:
            compute_qars(
                shelf_life=10,
                migration=2,
                sensitivity=0.5,
                exposure=0.5,
                compliance=0.2,
                t_threat=0,
            )
        self.assertIn("T_threat", str(ctx.exception))

    def test_t_threat_negative_raises(self) -> None:
        with self.assertRaises(QarsError):
            compute_qars(
                shelf_life=10,
                migration=2,
                sensitivity=0.5,
                exposure=0.5,
                compliance=0.2,
                t_threat=-1,
            )

    def test_lithuanian_high_risk_floor_override(self) -> None:
        base = compute_qars(
            shelf_life=1,
            migration=0.5,
            sensitivity=0.1,
            exposure=0.1,
            compliance=0.0,
            lt_high_risk=False,
        )
        self.assertLess(base.qars, HIGH_RISK_FLOOR)
        self.assertEqual(base.band, "Low")

        overridden = compute_qars(
            shelf_life=1,
            migration=0.5,
            sensitivity=0.1,
            exposure=0.1,
            compliance=0.0,
            lt_high_risk=True,
        )
        self.assertEqual(overridden.qars, HIGH_RISK_FLOOR)
        self.assertEqual(overridden.qars_linear, base.qars_linear)
        self.assertEqual(overridden.band, "High")
        self.assertTrue(overridden.lt_high_risk_override)

    def test_override_does_not_lower_already_high_score(self) -> None:
        result = compute_qars(
            shelf_life=20,
            migration=6,
            sensitivity=1.0,
            exposure=1.0,
            compliance=0.2,
            lt_high_risk=True,
        )
        self.assertGreaterEqual(result.qars, HIGH_RISK_FLOOR)
        self.assertEqual(result.qars, result.qars_linear)

    def test_contiguous_bands_no_gap(self) -> None:
        self.assertEqual(risk_band(0.349999), "Low")
        self.assertEqual(risk_band(0.35), "Medium")
        self.assertEqual(risk_band(0.649999), "Medium")
        self.assertEqual(risk_band(0.65), "High")
        # Explicitly no 0.64–0.65 gap: 0.64 is Medium, 0.65 is High.
        self.assertEqual(risk_band(0.64), "Medium")

    def test_default_parameters_match_pqc_lt(self) -> None:
        from qars_calc import DEFAULT_T_BUFFER, DEFAULT_T_THREAT, DEFAULT_WEIGHTS

        self.assertEqual(DEFAULT_T_THREAT, 12.0)
        self.assertEqual(DEFAULT_T_BUFFER, 3.0)
        self.assertEqual(DEFAULT_WEIGHTS, (0.30, 0.20, 0.25, 0.15, 0.10))

    def test_shared_reproducibility_vectors(self) -> None:
        fixtures = json.loads((ROOT / "tests" / "fixtures" / "qars-reproducibility.json")
                              .read_text(encoding="utf-8"))
        for fixture in fixtures:
            with self.subTest(id=fixture["id"]):
                if fixture.get("expected_error"):
                    with self.assertRaises(QarsError):
                        compute_qars(**fixture["inputs"])
                    continue
                result = compute_qars(**fixture["inputs"])
                expected = fixture["expected"]
                self.assertAlmostEqual(result.qars_linear, expected["qars_linear"], places=12)
                self.assertAlmostEqual(result.qars, expected["qars"], places=12)
                self.assertEqual(result.band, expected["band"])
                self.assertAlmostEqual(result.qars_final, expected["qars"], places=12)
                self.assertEqual(result.band_final, expected["band"])

    def test_invalid_api_inputs(self) -> None:
        base = dict(shelf_life=10, migration=2, sensitivity=0.5, exposure=0.5, compliance=0.2)
        invalid = {
            "shelf_life": [-1, math.inf, math.nan, True],
            "migration": [-1, math.inf, math.nan],
            "sensitivity": [-1, 1.01, math.inf, math.nan, True],
            "exposure": [-1, 1.01, math.inf, math.nan],
            "compliance": [-1, 1.01, math.inf, math.nan],
            "t_threat": [0, -1, math.inf, math.nan],
            "t_buffer": [0, -1, math.inf, math.nan],
            "weights": [(0.3, 0.2), (0.3, 0.2, 0.25, 0.15, 0.2),
                        (-0.1, 0.2, 0.25, 0.15, 0.5),
                        (math.nan, 0.2, 0.25, 0.15, 0.1),
                        (math.inf, 0.2, 0.25, 0.15, 0.1),
                        (True, 0, 0, 0, 0), "0.123", None],
            "lt_high_risk": ["false", 1, 0, "unknown"],
        }
        for key, values in invalid.items():
            for value in values:
                with self.subTest(key=key, value=value), self.assertRaises(QarsError):
                    compute_qars(**{**base, key: value})

    def test_unknown_policy_is_not_assessed_negative(self) -> None:
        base = dict(shelf_life=1, migration=0.5, sensitivity=0.1, exposure=0.1, compliance=0)
        unknown = compute_qars(**base)
        negative = compute_qars(**base, lt_high_risk=False)
        positive = compute_qars(**base, lt_high_risk=True)
        self.assertEqual(unknown.lt_policy_status, "unknown")
        self.assertIsNone(unknown.qars_final)
        self.assertIsNone(unknown.band_final)
        self.assertEqual(unknown.qars, unknown.qars_linear)
        self.assertEqual(negative.lt_policy_status, "no")
        self.assertEqual(negative.qars_final, negative.qars_linear)
        self.assertEqual(positive.lt_policy_status, "yes")
        self.assertEqual(positive.qars_final, 0.65)

    def test_nondefault_weights(self) -> None:
        result = compute_qars(shelf_life=10, migration=2, sensitivity=0.5,
                              exposure=0.5, compliance=0.2,
                              weights=(0.4, 0.2, 0.2, 0.1, 0.1))
        expected = 0.4 * 10 / 12 + 0.2 * 2 / 3 + 0.2 * 0.5 + 0.1 * 0.5 + 0.1 * 0.2
        self.assertAlmostEqual(result.qars_linear, expected, places=12)

    def test_csv_flags_and_weights(self) -> None:
        row = dict(shelf_life="1", migration="0.5", sensitivity="0.1", exposure="0.1")
        self.assertEqual(score_row(row)["lt_policy_status"], "unknown")
        for value, expected in (("unknown", "unknown"), ("true", "yes"), ("false", "no"),
                                ("yes", "yes"), ("no", "no")):
            self.assertEqual(score_row({**row, "lt_high_risk": value})["lt_policy_status"], expected)
        for value in ("", "fales", "2", "none"):
            with self.subTest(value=value), self.assertRaises(QarsError):
                score_row({**row, "lt_high_risk": value})
        with self.assertRaises(QarsError):
            score_row({**row, "w1": "0.3"})
        weights = {"w1": "0.3", "w2": "0.2", "w3": "0.25", "w4": "0.15", "w5": "0.1"}
        self.assertAlmostEqual(score_row({**row, **weights})["qars"], 0.09833333333333334, places=12)
        with self.assertRaises(QarsError):
            score_row({**row, **weights, "w2": "NaN"})

    def test_cli_and_csv_entry_points(self) -> None:
        command = [sys.executable, str(ROOT / "scripts" / "qars_calc.py")]
        base = ["score", "--shelf-life", "1", "--migration", "0.5",
                "--sensitivity", "0.1", "--exposure", "0.1", "--json"]
        for flag, status, final in (("", "unknown", None), ("--lt-not-high-risk", "no", 0.09833333333333334),
                                    ("--lt-high-risk", "yes", 0.65)):
            proc = subprocess.run(command + base + ([flag] if flag else []),
                                  capture_output=True, text=True)
            self.assertEqual(proc.returncode, 0, msg=proc.stderr)
            row = json.loads(proc.stdout)
            self.assertEqual(row["lt_policy_status"], status)
            if final is None:
                self.assertIsNone(row["qars_final"])
            else:
                self.assertAlmostEqual(row["qars_final"], final, places=12)
        for value in ("NaN", "inf", "-1", "1.01"):
            args = base.copy()
            args[args.index("--sensitivity") + 1] = value
            proc = subprocess.run(command + args, capture_output=True, text=True)
            self.assertEqual(proc.returncode, 2, msg=proc.stderr)
            self.assertEqual(proc.stdout, "")
        with tempfile.TemporaryDirectory() as temp_dir:
            path = Path(temp_dir) / "scores.csv"
            path.write_text("asset_id,shelf_life,migration,sensitivity,exposure,lt_high_risk\n"
                            "bad,1,0.5,NaN,0.1,false\n", encoding="utf-8")
            proc = subprocess.run(command + ["csv", str(path), "--json"],
                                  capture_output=True, text=True)
            self.assertEqual(proc.returncode, 2, msg=proc.stderr)
            self.assertIn("CSV line 2", proc.stderr)
            self.assertEqual(proc.stdout, "")
            path.write_text("asset_id,shelf_life,migration,sensitivity,exposure,lt_high_risk\n"
                            "ok,1,0.5,0.1,0.1,unknown\n", encoding="utf-8")
            result = score_csv(str(path))[0]
            self.assertIsNone(result["qars_final"])
            self.assertEqual(result["lt_policy_status"], "unknown")
            path.write_text("shelf_life,migration,sensitivity,exposure,exposure\n"
                            "1,0.5,0.1,0.1,0.1\n", encoding="utf-8")
            with self.assertRaises(QarsError):
                score_csv(str(path))


if __name__ == "__main__":
    unittest.main()
