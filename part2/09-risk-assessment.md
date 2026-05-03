---
title: "9 A – Assessment of Quantum Risk"
authors: PAREK Editorial Team
revision: 0.2
date: 2026-05-03
---

# 9 A – Assessment of Quantum Risk

> **Purpose of this chapter** — define a repeatable, data-driven methodology for quantifying how urgently each system, data set or supplier must migrate to post-quantum cryptography. The output of this stage — **Quantum-Adjusted Risk Scores (QARS)**, complemented by the **Lithuanian high-risk classification** — feeds Road-mapping (§10) and underpins budget and resource prioritisation.

## 9.1 Why risk scoring matters

Cryptographic migration budgets are finite, systems are heterogeneous, and CRQC timelines are uncertain. A robust risk model ensures that *business-critical, long-lived* data is protected first, while low-impact assets follow a just-in-time trajectory. Without quantification, organisations either under-invest (and face data-exposure liability) or over-invest (and stall other security priorities). The QARS model harmonises quantitative (years, euros, CVSS scores) and qualitative (business impact, regulatory penalty) inputs into a single comparable metric — anchored in `[KAGAI-2025, CAMPBELL-2025, JENA-2025]` and the canonical Mosca framing.

## 9.2 Inputs and prerequisites

| Input                                 | Source                   | Refresh cadence |
| ------------------------------------- | ------------------------ | --------------- |
| Cryptography Bill of Materials (CBOM) | Stage P (§8)             | Nightly         |
| Lithuanian inventory taxonomy         | `[LT-CRYPTO-INVENTORY-FORM]` | At inventory refresh (≤ 36 months) |
| Data-classification registry          | GDPR / NIS2 policy owners | Quarterly       |
| CRQC threat horizon (`T_threat`)      | §5 + `[GRI-2024, GRI-2025, IBM-ROADMAP-2025]` | Annual + ad hoc |
| Migration effort estimates            | Architecture & dev-ops   | Sprintly        |
| Exposure Surface Index (ESI)          | Pentest / vuln-scan teams | Monthly         |
| LT high-risk criteria (55.4.1–55.4.5) | `[LT-PQC-GUIDELINES, Annex 1]` | At inventory refresh |

If any CBOM asset lacks a data-classification tag or migration estimate, it is flagged "information incomplete" and cannot be scored until gaps are resolved.

## 9.3 The QARS formula

PAREK extends Mosca's inequality into a **multi-factor linear model** with a hard high-risk override:

```
QARS_linear = w1·(T_shelf / T_threat) + w2·(T_migration / T_buffer) + w3·Data_Sensitivity
            + w4·Exposure_Surface + w5·Compliance_Penalty

QARS = max(QARS_linear, 0.65)  IF the asset meets ANY LT high-risk criterion 55.4.1–55.4.5
QARS = QARS_linear              otherwise
```

| Symbol               | Explanation                                   | Scale |
| -------------------- | --------------------------------------------- | ----- |
| `T_shelf`            | Required confidentiality window (years)       | 0–25+ |
| `T_threat`           | Forecast years until CRQC (default = 9)       | 0–20  |
| `T_migration`        | Estimated time to complete PQC rollout (yrs)  | 0–10  |
| `T_buffer`           | Policy-set buffer (yrs, default = 2)          | fixed |
| `Data_Sensitivity`   | GDPR Level 1–3 or internal A–E scale          | 0.1–1 |
| `Exposure_Surface`   | Normalised count of public endpoints & CVEs   | 0–1   |
| `Compliance_Penalty` | 0.2 if asset falls under NIS2 essential / DORA / CRA | 0 / 0.2 |

Default weights `w₁…w₅` = **0.30 / 0.20 / 0.25 / 0.15 / 0.10**, re-tuneable at sector level. QARS outputs a **unitless value between 0 and 1** where ≥ 0.65 = *high*, 0.35–0.64 = *medium*, < 0.35 = *low*.

### 9.3.1 Lithuanian high-risk override (criteria 55.4.1–55.4.5)

A system is classified **high quantum-risk** automatically — *and floored at QARS = 0.65 regardless of the linear computation* — if at least one of the following is satisfied `[LT-PQC-GUIDELINES, Annex 1]`:

1. Failure or data loss prevents continuation of the cybersecurity subject's essential functions.
2. Failure, unauthorised access, disclosure, alteration or loss harms Lithuanian national security, public security or state-institution functions.
3. Failure or data-protection breach creates legal liability (incl. GDPR fines, contractual penalties, IP loss).
4. Confidentiality of processed/stored data must be assured by law for **≥ 10 years**.
5. PQC deployment, due to network/architectural/compatibility constraints, would take **> 8 years**.

This override is what regulators and auditors will look for first under NKSC oversight; QARS otherwise serves as the granular prioritisation signal.

## 9.4 Data-collection pipeline

1. **Ingest** — nightly ETL job pulls CBOM JSON, joins CMDB IDs, merges data-classification tags and the LT inventory mapping.
2. **Enrich** — scrape CVE feeds (NVD) to calculate Exposure Surface Index for IP addresses/certs.
3. **Estimate** — dev-ops provides story-point-based migration effort which converts to months via team velocity; long durations (> 8 yrs) trigger LT criterion 55.4.5.
4. **Compute** — Python microservice (`scripts/qars_calc.py`) applies the formula and the LT override; outputs per-asset records to Postgres and Grafana.
5. **Validate** — security architects review anomalies (e.g., LT-flagged but QARS_linear < 0.35) via Jira workflow.

All stages run in a dedicated Kubernetes namespace with signed container images; audit logs export to Splunk for regulator access.

## 9.5 Visualising risk

Default dashboards include:

- **Heat-map** — assets on x-axis (systems) vs. y-axis (QARS); colour gradient highlights urgency; LT-overridden assets are outlined.
- **Scatter** — `T_shelf` on x, `T_migration` on y; diagonal line shows Mosca boundary.
- **Burndown** — number of LT high-risk assets over time; **target trend = zero by 2031-01-01**.

Grafana JSON for these panels is stored under `assets/grafana/qars_dash.json`.

## 9.6 Quality gate G2 — QARS sign-off

Before Stage R can commence, the CISO (or delegate, plus the NKSC liaison for Lithuanian essential entities) must approve:

1. **Coverage** — ≥ 90 % of in-scope assets have non-null QARS.
2. **Accuracy** — sample audit (10 %) shows < 5 % variance between estimated and observed parameters.
3. **LT override applied** — every asset that triggers a 55.4.x criterion is flagged.
4. **Documentation** — methodology, weight settings, data sources captured in Confluence page `PQC/Risk-Method`.

Failure to meet criteria pauses migration planning; corrective actions logged in the *Risk Management* Jira project.

## 9.7 Scenario analysis

PAREK requires bi-annual **scenario runs** to test sensitivity:

| Scenario ID        | `T_threat` assumption | Outcome metric           | Implication                        |
| ------------------ | --------------------- | ------------------------ | ---------------------------------- |
| **S-A (Fast)**     | 5 yrs (2031)          | Δ High-risk assets + 35 % | Budget re-prioritisation needed    |
| **S-B (Baseline)** | 9 yrs (2035)          | n/a                      | Reference roadmap                  |
| **S-C (Delayed)**  | 14 yrs (2040)         | Δ Budget – 18 %          | Optional slow-track for low assets |

Results feed the CFO's risk-adjusted cost model; Stage R picks whichever roadmap keeps high-risk completion ≤ 3 years before `T_threat` *and* meets the **LT 2031-01-01** binding deadline.

## 9.8 Integration with supplier risk

Supplier CBOMs (Tier 1 & 2) receive QARS as well. Additional factor `Supplier_Maturity` (scale 0–0.2) reduces QARS if a vendor demonstrates crypto-agility lab results and a published PQC roadmap. Non-compliant suppliers auto-escalate to *Supplier Risk Queue* (§13) and may face contract penalties.

## 9.9 Common pitfalls & mitigations

1. **Stale data** — automate nightly refresh; raise alert if CBOM timestamp > 7 days.
2. **Weight gaming** — lock weights quarter-by-quarter; require Steering approval for changes.
3. **False precision** — present score bands (high/med/low) to execs, not raw decimals.
4. **Blind spots** — add an "Unknown" category and track a reduction KPI.
5. **Ignoring the LT override** — implement criteria 55.4.x as a pipeline check that *cannot* be bypassed by the linear model.

## 9.10 Outputs

- `risk_registry.csv` — asset-level QARS, drivers, LT override flag, timestamp.
- Grafana dashboard — URL `/d/qars/quantum-risk`.
- Executive slide deck template (`assets/templates/qars-brief.pptx`).
- LT high-risk-system list ready for NKSC submission.

## 9.11 Next steps

Hand off risk-registry to Stage R for roadmap planning. Schedule next scenario analysis within 6 months — or sooner if IBM announces a working QEC module (Kookaburra 2026 milestone) `[IBM-ROADMAP-2025]`.

## 9.12 References

This chapter cites: `[NIST-FIPS-203]`, `[NIST-FIPS-204]`, `[NIST-FIPS-205]`, `[NIST-IR-8547]`, `[NIST-SP-1800-38B]`, `[GRI-2024]`, `[GRI-2025]`, `[IBM-ROADMAP-2025]`, `[KAGAI-2025]`, `[CAMPBELL-2025]`, `[JENA-2025]`, `[LT-PQC-GUIDELINES]`, `[LT-CRYPTO-INVENTORY-GAIRES]`, `[LT-CRYPTO-INVENTORY-FORM]`. Full entries in §20.
