---
title: "18 Templates, Check-lists & Sample Artefacts"
authors: PAREK Editorial Team
revision: 0.4
date: 2027-01-01
---

# 18  Templates, Check‑lists & Sample Artefacts


> **Purpose** – catalogue the ready‑to‑use artefacts that accelerate PAREK implementation: spreadsheets, questionnaires, run‑books and document stubs. **Shipped starter files** live in the repository **`templates/`** folder; clone or reference them directly in implementations.

Companion bilingual calculators and inventory tools: **[pqc.lt](https://www.pqc.lt/)** (LT) and **[pqc.lt/en](https://www.pqc.lt/en/)** (EN).

| # | Template name | Purpose | Format | Status | Repo path |
|---|---------------|---------|--------|--------|-----------|
| 1 | **CBOM example (CycloneDX 1.6)** | Reference `cryptographic-asset` / `cryptoProperties` structure | `.cdx.json` | **Shipped** | `templates/cbom-example.cdx.json` |
| 2 | **Asset inventory CSV** | Baseline inventory columns for Stage P | `.csv` | **Shipped** | `templates/inventory-template.csv` |
| 3 | **QARS input CSV** | Inputs for `scripts/qars_calc.py` risk scoring | `.csv` | **Shipped** | `templates/qars-input-template.csv` |
| 4 | **Control-to-evidence matrix** | Maps binding law vs PAREK best practice to evidence artefacts | `.csv` | **Shipped** | `templates/control-evidence-matrix.csv` |
| 5 | **CBOM JSON Schema** | Extended validation beyond CycloneDX core | `.json` | **Planned** | `templates/cbom-schema/` (TBD) |
| 6 | **Supplier Questionnaire (Q‑PQC‑001)** | Vendor crypto posture & roadmap (Tier 1/2) | `.docx` | **Planned** | — |
| 7 | **PQC Contract Annex** | Standard legal clause bundle (CRA‑aligned) | `.docx` | **Planned** | — |
| 8 | **Migration Run‑book Stub** | Markdown skeleton for Stage E deployments | `.md` | **Planned** | — |
| 9 | **Rollback Playbook** | Script + checklist for emergency cipher rollback | `.sh` + `.md` | **Planned** | — |
| 10 | **KPI Dashboard JSON** | Grafana import for executive KPI panel | `.json` | **Planned** | — |
| 11 | **Incident Report Form (ENISA style)** | 72‑hour notification template for NIS 2 major incidents | `.docx` | **Planned** | — |
| 12 | **Lessons‑Learned Retrospective Deck** | Slide deck for post‑migration review meetings | `.pptx` | **Planned** | — |

### How to use (shipped templates)

1. **Copy** the CSV or CBOM file from `templates/` into your programme workspace.
2. **Complete** required fields per column headers and §8 inventory guidance.
3. **Version‑control** completed artefacts in your project folder (`/project/<work-package>/docs/`).
4. **Run** `scripts/qars_calc.py` with `templates/qars-input-template.csv` as a structural guide for QARS batch scoring.

### Planned additions

| Template | Owner | Status |
|----------|-------|--------|
| KPI auto‑emailer script | CGO‑DevOps | **Planned** |
| CBOM→Neo4j import Lambda | DevOps‑Infra | **Planned** |