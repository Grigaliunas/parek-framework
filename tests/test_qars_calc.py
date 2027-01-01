#!/usr/bin/env python3
"""Unit tests for scripts/qars_calc.py (PAREK / pqc.lt canonical QARS)."""

from __future__ import annotations

import math
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from qars_calc import (  # noqa: E402
    HIGH_RISK_FLOOR,
    QarsError,
    compute_qars,
    risk_band,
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


if __name__ == "__main__":
    unittest.main()
