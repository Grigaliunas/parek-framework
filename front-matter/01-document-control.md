---
title: "1 Document Control & Revision History"
authors: PAREK Editorial Team
revision: 0.4.2
date: 2027-01-01
---

# 1 Document Control & Revision History

> This file provides the authoritative revision history for the *PAREK Framework — EU Post-Quantum Cryptography Transition Handbook*. Update **only** via pull-request. Each entry must be approved by the Handbook Steering Committee.

| Version | Date (YYYY-MM-DD) | Editor                | Section(s) changed | Change description |
| ------- | ----------------- | --------------------- | ------------------ | ------------------ |
| 0.1     | 2025-06-24        | PAREK Editorial Team  | Initial skeleton   | Created document control template |
| 0.2     | 2026-05-03        | PAREK Editorial Team  | 02, 04, 05, 06, 07, 09, 10, 11, 12, 13, 15, 16, 17, 19; new 20 | Refreshed for finalised NIST FIPS 203/204/205, FIPS 206 draft and HQC selection; added EU Coordinated Implementation Roadmap (NIS-CG, June 2025); incorporated Lithuanian Cyber Security Law (XII-1428, NIS2 transposition) and the KAM PQC transition guidelines (Feb 2026) with national milestones (2027-05-01, 2031-01-01, 2036-01-01); corrected misidentified "RFC 9399"; replaced obsolete "BIKE" reference with HQC; consolidated bibliography in §20. |
| 0.3     | 2027-01-01        | PAREK Editorial Team  | 01–20; README; scripts; templates | P1 package: NIST 2026-12-30 accelerated schedule; FIPS 206 in development; SP 800-227 final; LT Resolution No. 185; QARS/pqc.lt + qars_calc.py; CycloneDX cryptographic-asset; RFC 10024; CRA dates; Mosca fix; core templates; README/OpenPGP cleanup. |
| 0.4     | 2027-01-01        | PAREK Editorial Team  | 04, 06–16, 18; README; examples; templates; scripts; CI | P2: CBOM schema hotfixes; unified G1–G4; KPI alignment; tiered cadence; RACI single-A; worked examples; control-evidence matrix; PDF/CI hardening. |

| 0.4.2   | 2027-01-01        | PAREK Editorial Team  | 06, 09; CLI, tests, citation metadata | Input validation, explicit LT policy status, shared vectors, citation and release tag consistency. |

**Release history:** v0.4.0 and v0.4.1 used the same P3 snapshot with 0.4.0 citation metadata. The 0.4.2 candidate aligns the metadata before tagging; no historical tags are rewritten.

### How to update
1. Increment the **version** number using semantic version format (e.g., `0.4.2`, `1.0.0`).
2. Add a concise **change description** (≤ 200 characters per cell).
3. If multiple sections change, list comma-separated section numbers in **Section(s) changed**.
4. Verify any newly cited URL works as of the change date and add the citation under §20.
5. Commit and open a pull request tagged `#document-control`.
