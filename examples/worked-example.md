---
title: "Worked Examples — SME and Enterprise PAREK Profiles"
authors: PAREK Editorial Team
revision: 0.4
date: 2027-01-01
---

# Worked Examples — SME and Enterprise PAREK Profiles

> **Purpose** — two end-to-end narratives showing how organisations with different scale apply the PAREK lifecycle **without** mandating a single commercial stack. Cross-reference §7–§12, `scripts/qars_calc.py`, and `templates/`.

---

## Profile 1 — Lightweight SME / Municipality (pre-2027-05-01)

**Context:** ~120 FTE, on-premise web + SaaS payroll, NKSC-supervised **important** entity. No Kubernetes, Kafka, Neo4j, ServiceNow, or Splunk.

### P — Inventory (target: LT 2027-05-01)

1. Copy `templates/inventory-template.csv`; assign owners per system row.
2. Run grep/binary discovery and vendor questionnaires; map SaaS TLS endpoints manually.
3. Export first CycloneDX CBOMs for internet-facing apps only; track gaps in a spreadsheet **gap register**.
4. **G1:** Reach ≥ 95 % CBOM coverage **or** invoke G1 exception for two LT high-risk systems (public citizen portal, municipal payment API) and score them in Stage A while closing gaps via CAPA.

### A — QARS

```bash
./scripts/qars_calc.py score \
  --shelf-life 8 --migration 3 \
  --sensitivity 0.6 --exposure 0.7 --compliance 0.3
```

This command leaves criteria assessment unknown and reports a provisional base score only. Review applicable system criteria before using a final policy score. Record scores in `risk_registry.csv` (columns from `templates/qars-input-template.csv`). **G2:** CISO signs the heatmap (email + PDF sufficient for SMEs).

### R — Roadmap

- Single **roadmap spreadsheet** (waves: portal Q3 2027, payment Q1 2028, remainder by 2031-01-01).
- Supplier: request signed CBOM + hybrid TLS test date **2027-12-31** per §13.5.

### E — Execution

- Enable **X25519MLKEM768** on the reverse proxy; keep rollback flag documented with 72 h risk acceptance.
- No HSM: use cloud QTSP or national PKI with hybrid certs when available.

### K — Governance

- Monthly manual check: unsupported ciphers (K-1 = 0), CBOM age (P-1 trend), supplier attestation folder (SC-1).
- Tiered scanning: **weekly** delta for standard estate (§8.7); no hourly tier until internet-facing coverage is complete.

---

## Profile 2 — Large Enterprise / Essential Entity

**Context:** Multi-region bank, full CBOM graph, formal PMO, LT **essential** entity.

### P — Inventory & CBOM

- Automated discovery + supplier ingest (§13); **P-1** target ≥ 98 %.
- **Tiered cadence:** hourly deltas on Tier-1 internet banking; nightly on core ledgers; weekly elsewhere; full re-lock every 36 months.
- **G1** passed programme-wide with documented exceptions logged in Jira `INV-CAPA`.

### A — QARS with reference vector

Canonical calculator output (unit-tested reference vector):

```bash
./scripts/qars_calc.py score \
  --shelf-life 10 --migration 2 \
  --sensitivity 0.5 --exposure 0.5 --compliance 0.2 \
  --lt-not-high-risk
# Synthetic assessed-negative example: QARS ≈ 0.603 (Medium)
# The separate PAREK floor applies for an explicitly high-risk applicable system.
```

Enterprise runs batch mode over `templates/qars-input-template.csv`, loads `risk_registry.csv` into Postgres/Grafana, and records applicable LT system classifications and applies the separate PAREK floor per §9.3. **G2:** CISO + NKSC liaison sign-off on registry accuracy (10 % sample audit).

### R — Prioritised roadmap

- Master Gantt in GitLab Roadmaps; **A-1** burndown target **zero high-risk by 2031-01-01**.
- **G3** packets bundle budget approval, pen-test results, rollback drill evidence, Thales/Entrust HSM PQC firmware certs.

### E — Canary execution & rollback

- Pattern **M-H-TLS** on API gateway; **M-Sym-Wrap** for archive keys (HKDF + AES-KW, §11.2).
- Rollback requires risk acceptance + SOC alerts on classical-only downgrade (§11.5).

### K — Key governance & KPIs

- Dashboards: **P-1**, **K-1**, **K-2**, **SC-1**, **LT-1**–**LT-3** (§12.4, §15).
- **G4:** three green months on executive KPIs or formal wave closure before programme de-escalation.

---

## Artefact index

| Artefact | SME path | Enterprise path |
| -------- | -------- | --------------- |
| Inventory | `templates/inventory-template.csv` | CBOM repo + supplier ingest |
| QARS | `scripts/qars_calc.py` CLI | Batch CSV + Grafana |
| Evidence vs law | `templates/control-evidence-matrix.csv` | Same matrix + audit binders |
| Gates | §7.7 checklist in spreadsheet | Jira workflow + §10.8 |

See also [§7 Framework Overview](../part1/07-framework-overview.md) and [README](../README.md).
